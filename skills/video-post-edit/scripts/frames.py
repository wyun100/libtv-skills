"""逐帧处理或分析视频，按 CPU 核数并行(多进程)。

    import sys; sys.path.insert(0, "skills/edit-composition-project-handbook/examples")
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    from frames import map_video, scan_video, pmap

    # 出片：每一帧交给 fn 改，画面换成改过的，声音原样带上
    def draw(img, t):             # img：H×W×3 的 uint8 RGB 数组(numpy)；t：这一帧在源视频里的秒数
        img[:40] = 0              # 原地改或返回新数组都行，尺寸要和原来一样
        return img
    map_video("src/a.mp4", "work/a_drawn.mp4", draw)              # 可加 start=、end=(秒)只处理一段

    # 分析：每帧算一个结果，返回按时间排好的 [(t, 结果), ...]
    def brightness(img, t):
        return float(img.mean())
    vals = scan_video("src/a.mp4", brightness, step=2, scale=0.5)  # 每 2 帧取 1 帧、缩到一半再算

    # 一批彼此独立的活(一组图片、几个参数)：按顺序返回结果
    outs = pmap(render_one, ["a.png", "b.png"])

    # 试参数：几组结果拼成一张对比图，每格标上参数，一次看完
    sheet(["work/t/c1.png", "work/t/c2.png", "work/t/c3.png"], ["contrast=1.0", "1.1", "1.2"], "work/t/sheet.jpg")

一个 Python 进程里的逐帧循环只用得上一个核。这里把视频按时间切成 workers 段(缺省等于核数)，每段一个进程
各自解码、处理、编码，最后无损拼起来，帧数、时间和原片逐帧对齐。子进程是 fork 出来的：fn 可以是任何函数，
加载好的模型、查找表放在全局变量里子进程直接共用，不用每帧重新加载。
- 手机竖拍(编码是横的、带旋转标记)：img 按显示方向给(竖的)，写出的视频也是竖的；
- 可变帧率(手机录像、录屏常见)：先按素材自己的帧率(取不低于它的标准帧率，如 30、60)转成恒定帧率再处理，
  stderr 会说一句；时长不变、不丢段落。
2026-10-26 16 核沙箱：1080×1920 300 帧，每帧 PIL 画字加模糊发光，单进程循环 79.7 秒，map_video 13.1 秒，
两者逐帧一致(最低 PSNR 47.5 dB)。
"""
import json
import multiprocessing as mp
import os
import subprocess
import tempfile

import numpy as np

# 可变帧率转恒定帧率时取的标准帧率(分数)
STD_RATES = [(24000, 1001), (24, 1), (25, 1), (30000, 1001), (30, 1), (48, 1), (50, 1), (60000, 1001), (60, 1),
             (100, 1), (120000, 1001), (120, 1)]

__all__ = ["map_video", "scan_video", "pmap", "sheet", "probe"]


def _ratio(s):
    try:
        num, den = (s or "0/0").split("/")
        return float(num) / float(den) if float(num) > 0 and float(den) > 0 else 0.0
    except ValueError:
        return 0.0


def _frame_rate(src, v, n, dur):
    """(帧率, 可变帧率时转恒定用的标准帧率分数或 None)。

    r_frame_rate 与 avg_frame_rate 一致、帧数也等于时长 × 帧率，就是恒定帧率。否则读每帧的时间戳(只读包头，不解码；
    mkv/webm 的 avg_frame_rate 是头里写的标称值，可变帧率也照样和 r_frame_rate 一样，只能靠帧数和时间戳看出来)：
    间隔基本相同 → 恒定帧率，只是两个字段写得不一样，用平均帧率；间隔忽长忽短 → 可变帧率，
    取不低于最密处帧率的标准帧率(最密处按间隔的第 10 百分位算，零星的抖动不算)。"""
    r, a = _ratio(v.get("r_frame_rate")), _ratio(v.get("avg_frame_rate"))
    if r and a and abs(r - a) <= r * 0.002 and abs(n - dur * r) <= max(2, n * 0.01):
        return r, None
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time",
                          "-of", "csv=p=0", src], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    pts = sorted(float(x) for x in out.replace(",", " ").split() if x.replace(".", "", 1).replace("-", "", 1).isdigit())
    d = np.diff(pts)
    d = d[d > 1e-6]
    if len(d) < 3:
        return a or r or 30.0, None
    med = float(np.median(d))
    if np.mean(np.abs(d - med) > max(0.0015, med * 0.02)) < 0.02:
        return 1 / float(np.mean(d)) if not a else a, None
    peak = 1 / float(np.percentile(d, 10))
    ok = [x for x in STD_RATES if x[0] / x[1] >= peak * 0.98] or STD_RATES[-1:]
    return peak, min(ok, key=lambda x: abs(x[0] / x[1] - peak))


def probe(src):
    """宽、高(按显示方向：带旋转标记的竖拍给竖的宽高)、帧率、帧数、时长、有没有声音、是否可变帧率。"""
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "stream=codec_type,width,height,avg_frame_rate,r_frame_rate,nb_frames:stream_side_data=rotation"
                          ":stream_tags=rotate:format=duration",
                          "-of", "json", src], capture_output=True, text=True, encoding="utf-8", errors="replace", check=True).stdout
    d = json.loads(out)
    v = next(s for s in d["streams"] if s.get("codec_type") == "video")
    dur = float(d.get("format", {}).get("duration") or 0)
    n = int(v.get("nb_frames") or 0)
    if not n:  # mkv、webm 不写帧数：数一遍包(只读包头，很快)
        c = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                            "stream=nb_read_packets", "-of", "csv=p=0", src], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout.strip()
        n = int(c) if c.isdigit() else 0
    fps, vfr = _frame_rate(src, v, n, dur)
    n = n or int(round(dur * fps))
    # 解码时 ffmpeg 会按旋转标记把画面转正，拿到的帧是显示方向的；宽高也按显示方向报，否则按编码宽高切帧会花屏。
    rot = next((sd["rotation"] for sd in v.get("side_data_list") or [] if "rotation" in sd), None)
    rot = int(round(float(rot if rot is not None else (v.get("tags") or {}).get("rotate", 0))))
    w, h = int(v["width"]), int(v["height"])
    if rot % 180:
        w, h = h, w
    return {"width": w, "height": h, "fps": fps, "frames": n, "duration": dur, "vfr": vfr,
            "has_audio": any(s.get("codec_type") == "audio" for s in d["streams"])}


def _cfr(src, info):
    """可变帧率的素材先转成恒定帧率(画质近无损，声音原样)，返回 (新路径, 新 probe)；恒定帧率原样返回。
    转好的文件按源文件路径、大小、修改时间缓存在临时目录，同一个素材再处理不用重转。"""
    if not info["vfr"]:
        return src, info
    num, den = info["vfr"]
    st = os.stat(src)
    key = "%s-%d-%d-%d-%d" % (os.path.basename(src), st.st_size, int(st.st_mtime), num, den)
    base = os.path.join(tempfile.gettempdir(), "frames-cfr", key)
    tmp = next((base + e for e in (".mp4", ".mkv") if os.path.exists(base + e)), None)
    if not tmp:
        import sys
        print("frames.py: %s 是可变帧率(平均 %.2f fps，最密处约 %.0f fps)，先按 %.3g fps 转成恒定帧率再处理" % (
            src, info["frames"] / info["duration"] if info["duration"] else 0, info["fps"], num / den), file=sys.stderr)
        os.makedirs(os.path.dirname(base), exist_ok=True)
        # 先写 mp4(时间戳精度高)；声音编码 mp4 装不下时(vorbis 等)改写 mkv。fps 滤镜按时间取帧，时长和原片一样。
        for ext in (".mp4", ".mkv"):
            r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-map", "0:v:0", "-map", "0:a?",
                                "-vf", "fps=%d/%d" % (num, den), "-c:v", "libx264", "-preset", "veryfast", "-crf", "10",
                                "-c:a", "copy", base + ".part" + ext], capture_output=True, text=True, encoding="utf-8", errors="replace")
            if r.returncode == 0:
                tmp = base + ext
                os.replace(base + ".part" + ext, tmp)
                break
        else:
            raise RuntimeError("可变帧率转恒定帧率失败：" + r.stderr[-500:])
    return tmp, probe(tmp)


def _rate(fps):
    """帧率写成分数(29.97 → 30000/1001)，改时间戳时不累积误差。"""
    for den in (1, 1001):
        num = round(fps * den)
        if abs(num / den - fps) < 1e-3:
            return num, den
    return round(fps * 1000), 1000


def _workers(n):
    return max(1, min(n or os.cpu_count() or 1, os.cpu_count() or 1))


def _chunks(f0, f1, k):
    """把 [f0, f1) 帧切成最多 k 段，每段至少 1 帧。"""
    k = max(1, min(k, f1 - f0))
    step = (f1 - f0) / k
    edges = [f0 + round(i * step) for i in range(k)] + [f1]
    return [(a, b) for a, b in zip(edges, edges[1:]) if b > a]


def _decode(src, a, n, fps, vf=None):
    # 从帧号 a 开始解 n 帧。-ss 落在两帧中间，取到的第一帧正好是第 a 帧(按时间戳精确跳转)；
    # passthrough：跳转后第一帧的时间戳离 0 有半帧，按恒定帧率输出会把它复制一份补齐。
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-ss", "%.6f" % max(0.0, (a - 0.5) / fps), "-i", src, "-frames:v", str(n),
           "-fps_mode", "passthrough"]
    if vf:
        cmd += ["-vf", vf]
    return subprocess.Popen(cmd + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)


def _frames(proc, w, h):
    size = w * h * 3
    while True:
        buf = proc.stdout.read(size)
        if len(buf) < size:
            return
        yield np.frombuffer(buf, np.uint8).reshape(h, w, 3).copy()


_job = {}


def _map_chunk(args):
    src, dst, a, b, info, crf, threads = args
    fn, w, h, fps = _job["fn"], info["width"], info["height"], info["fps"]
    dec = _decode(src, a, b - a, fps)
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", "%dx%d" % (w, h), "-r", "%.6f" % fps, "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                            "-crf", str(crf), "-bf", "0", "-threads", str(threads), "-pix_fmt", "yuv420p", dst],
                           stdin=subprocess.PIPE)
    count = 0
    try:
        for i, img in enumerate(_frames(dec, w, h)):
            out = fn(img, (a + i) / fps)
            out = img if out is None else np.asarray(out)
            if out.shape != (h, w, 3):
                raise ValueError("fn 返回的画面尺寸 %s 和原视频 %s 不一样" % (out.shape, (h, w, 3)))
            enc.stdin.write(np.ascontiguousarray(out, np.uint8).tobytes())
            count += 1
    finally:
        enc.stdin.close()
        dec.stdout.close()
        dec.wait()
        enc.wait()
    if enc.returncode:
        raise RuntimeError("第 %d–%d 帧编码失败" % (a, b))
    return count


def map_video(src, dst, fn, start=None, end=None, workers=None, crf=16, audio=True):
    """逐帧用 fn(img, t) 改画面，写出 dst(H.264)。start/end 是秒，只处理这一段(输出也只有这一段)。"""
    src, info = _cfr(src, probe(src))
    fps = info["fps"]
    f0 = int(round((start or 0) * fps))
    f1 = min(info["frames"], int(round(end * fps))) if end else info["frames"]
    parts = _chunks(f0, f1, _workers(workers))
    threads = max(1, (os.cpu_count() or 1) // len(parts))
    tmp = tempfile.mkdtemp(prefix="frames-", dir=os.path.dirname(os.path.abspath(dst)) or ".")
    files = [os.path.join(tmp, "%03d.mp4" % i) for i in range(len(parts))]
    _job["fn"] = fn
    with mp.get_context("fork").Pool(len(parts)) as pool:
        counts = pool.map(_map_chunk, [(src, f, a, b, info, crf, threads) for f, (a, b) in zip(files, parts)])
    with open(os.path.join(tmp, "list.txt"), "w", encoding="utf-8") as f:
        f.writelines("file '%s'\n" % p for p in files)
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "list.txt")]
    if audio and info["has_audio"]:
        cmd += ["-ss", "%.6f" % (f0 / fps), "-t", "%.6f" % ((f1 - f0) / fps), "-i", src, "-map", "0:v", "-map", "1:a",
                "-c:a", "aac", "-b:a", "192k"]
    # 各段各自从 0 起算，按容器时长接起来会差几毫秒，下游按时间取帧会错位；统一改写成「第 i 帧 = i/帧率」
    # (各段编码时不用 B 帧，所以可以直接按帧序号改)。
    num, den = _rate(fps)
    subprocess.run(cmd + ["-c:v", "copy", "-bsf:v", "setts=ts=N*%d/(%d*TB)" % (den, num), "-r", "%d/%d" % (num, den),
                          "-movflags", "+faststart", dst], check=True)
    for p in files + [os.path.join(tmp, "list.txt")]:
        os.remove(p)
    os.rmdir(tmp)
    if sum(counts) != f1 - f0:
        print("frames.py: 处理了 %d 帧，按时长估计是 %d 帧(源视频可能是可变帧率)" % (sum(counts), f1 - f0))
    return dst


def _scan_chunk(args):
    src, a, b, info, step, scale = args
    fn, fps = _job["fn"], info["fps"]
    w, h = info["width"], info["height"]
    vf = None
    if scale and scale != 1:
        w, h = max(2, int(w * scale) // 2 * 2), max(2, int(h * scale) // 2 * 2)
        vf = "scale=%d:%d" % (w, h)
    out = []
    dec = _decode(src, a, b - a, fps, vf)
    try:
        for i, img in enumerate(_frames(dec, w, h)):
            if (a + i) % step == 0:
                t = (a + i) / fps
                out.append((t, fn(img, t)))
    finally:
        dec.stdout.close()
        dec.wait()
    return out


def scan_video(src, fn, step=1, scale=None, start=None, end=None, workers=None):
    """逐帧(每 step 帧取 1 帧、可先缩放 scale 倍)算 fn(img, t)，返回 [(t, 结果), ...]，按时间排好。"""
    src, info = _cfr(src, probe(src))
    fps = info["fps"]
    f0 = int(round((start or 0) * fps))
    f1 = min(info["frames"], int(round(end * fps))) if end else info["frames"]
    parts = _chunks(f0, f1, _workers(workers))
    _job["fn"] = fn
    with mp.get_context("fork").Pool(len(parts)) as pool:
        res = pool.map(_scan_chunk, [(src, a, b, info, max(1, step), scale) for a, b in parts])
    return [x for r in res for x in r]


def _call(x):
    return _job["fn"](x)


def pmap(fn, items, workers=None):
    """对一组彼此独立的输入并行跑 fn，按输入顺序返回结果。"""
    items = list(items)
    if not items:
        return []
    _job["fn"] = fn
    with mp.get_context("fork").Pool(_workers(min(workers or len(items), len(items)))) as pool:
        return pool.map(_call, items)


def sheet(images, labels=None, out="work/sheet.jpg", cols=None, width=1800):
    """把几张图(路径或 H×W×3 数组)拼成一张对比图，每格左上角写上 labels 里对应的字，返回 out。

    格子按第一张图的宽高比排，总宽 width 像素；cols 缺省按张数取近似正方形的排法。
    """
    from PIL import Image, ImageDraw, ImageFont

    ims = [Image.open(x).convert("RGB") if isinstance(x, str) else Image.fromarray(np.asarray(x, np.uint8)) for x in images]
    if not ims:
        raise ValueError("没有图")
    n = len(ims)
    cols = cols or max(1, int(np.ceil(np.sqrt(n))))
    rows = (n + cols - 1) // cols
    cw = width // cols
    ch = max(1, round(cw * ims[0].height / ims[0].width))
    canvas = Image.new("RGB", (cw * cols, ch * rows), (24, 24, 24))
    draw = ImageDraw.Draw(canvas)
    size = max(14, cw // 18)
    font = None
    for f in ("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"):
        if os.path.exists(f):
            font = ImageFont.truetype(f, size)
            break
    font = font or ImageFont.load_default()
    for i, im in enumerate(ims):
        x, y = (i % cols) * cw, (i // cols) * ch
        im = im.copy()
        im.thumbnail((cw, ch))
        canvas.paste(im, (x + (cw - im.width) // 2, y + (ch - im.height) // 2))
        text = str(labels[i]) if labels and i < len(labels) else str(i + 1)
        box = draw.textbbox((x + 8, y + 6), text, font=font)
        draw.rectangle((box[0] - 6, box[1] - 4, box[2] + 6, box[3] + 4), fill=(0, 0, 0))
        draw.text((x + 8, y + 6), text, font=font, fill=(255, 230, 0))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    canvas.save(out, quality=88)
    return out
