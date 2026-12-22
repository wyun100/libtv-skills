#!/usr/bin/env python3
"""按时间段剪：删掉(或只留下)一组时间段，或者按给定顺序从一条或几条素材里取段拼起来；画面按帧、声音按采样精确对齐，
接缝处短淡化防爆音，一次编码出片。

    python3 skills/edit-composition-project-handbook/examples/cut.py src/a.mp4 out/b.mp4 --remove "12.30-12.86,20.10-20.52"
    python3 skills/edit-composition-project-handbook/examples/cut.py src/a.mp4 out/b.mp4 --keep "0-3.7,3.9-6.27,7.1-30"
    python3 skills/edit-composition-project-handbook/examples/cut.py src/a.mp4 out/b.mp4 --plan work/cuts.json
    python3 skills/edit-composition-project-handbook/examples/cut.py src/a.mp4 out/b.mp4 --segments 3.2-5 src/b.mp4@0-2,6-7.5 3.2-4

    cuts.json 写 {"remove": [[12.30, 12.86, "呃"], ...]} 或 {"keep": [[0, 3.7], ...]}，第三项(原因)可省。

--keep / --remove 只针对一条素材，按时间先后保留(写乱了也按时间排、重叠的并起来)。要调换顺序、重复某一段、
几条素材交替拼，用 --segments 或 plan 里的 "segments"，段按写的顺序拼，可以重复、可以跨素材：
- 命令行：每项一个参数，「素材@时间段」或只写时间段(用位置参数里的那条素材)，一项里可以逗号连写几段(a.mp4@1-2,5-6)。
  素材名按最后一个 @ 拆开，文件名里有冒号、逗号、空格(加引号)都没关系。输入、输出两个位置参数写在 --segments 前面。
- plan：{"segments": [{"src": "src/a.mp4", "start": 3.2, "end": 5.0}, {"src": "src/b.mp4", "start": 0, "end": 2},
  {"start": 3.2, "end": 4.0}, ...]}，src 省略时用位置参数里的那条素材；每段可加 "fit"(见下)只管这一段。
  每段都写了 src 时可以不给输入，只给输出：cut.py out/b.mp4 --plan work/cuts.json
- 叠化(溶接)：plan 里某段写 "dissolve": 0.375，它和前一段之间叠化这么多秒；--dissolve 0.375 给所有接缝都叠化。
  叠化的两段都完整保留，前一段的结尾和后一段的开头重叠：画面交叉渐变、声音同时交叉淡化，两边重叠的是同一个
  时长(按成片帧取整)，所以叠化不会让音画错开；成片比各段加起来短，短的就是各处叠化的时长之和。
  叠化时长要短于相邻两段各自的长度。
- 画面硬切、声音过渡：plan 里某段写下面几项(可以同时写)，管的是它和前一段之间的接缝；画面照样在切点硬切，
  只有声音提前进来或延后离开，过渡区里前一段的声音淡出、这一段的声音淡入(恒定功率)。
    "audio_xfade": 0.25  声音以切点为中心交叉淡化这么多秒(切点前后各一半)；
    "l_cut": 0.5         前一段的声音越过切点、在这一段的画面下再响这么多秒；
    "j_cut": 0.4         这一段的声音提前这么多秒、在前一段的画面下就进来。
  --audio-xfade 0.25 给所有硬切的接缝都这样淡化(--keep / --remove 也能用)。过渡区里多出来的声音取素材在出点之后、
  入点之前本来的声音(余量)，每段的声音始终和它自己的画面对齐，成片时长、各段位置都和不写时一样，音画不会错开。
  也因此过渡区里听得到切点外面那一小段原声：删掉的字、气口落在过渡区里，会被淡淡地带出来，这种接缝用缺省的
  短淡化(不写这几项)或把过渡写短。余量不够(出点已到素材末尾、入点在素材开头)或过渡区比段还长时自动缩短，
  stderr 说一句，实际做了多长写在 .cuts.json 那个接缝的 audio_window 里(相对切点的起止秒数)。
  叠化的接缝声音已经交叉淡化，不能再写这几项。
- 几条素材画幅、帧率、声音规格不一样时统一成成片的：画幅缺省取第一段素材的(--size 1080x1920 指定)，帧率缺省取第一段
  素材的(--fps 30 指定)，声音统一成 48k(声道数一样就照旧，不一样就统一成立体声)。比例不同的素材按 --fit 放进画面：
  contain(缺省)整张放进去、空处垫同一画面的模糊放大(--pad black 或 --pad "#202020" 换成纯色)，录屏、幻灯片、带字的
  画面都不会被裁；实拍要铺满时用 --fit cover，等比放大、裁掉多出来的(主体不在正中先用 reframe 取好景)。
  没有声音的素材那几段补静音，纯音频素材放进有画面的成片那几段是黑场。
- 同一条素材首尾相接的相邻两段自动并成一段(不留接缝)。--keep / --remove 加了 --size 或 --fps 也按这里的规则出片。

去口水词、压气口、删重复和废话、粗剪精剪，都是「决定删哪些段」+「把剩下的拼起来」。后一半交给它：
- 时间按帧对齐(四舍五入到最近的帧边界)，画面挑原片的帧、不补帧，声音取同一段时间的采样，音画不会错位；
- 每个接缝两边各淡化 --fade 秒(缺省 0.012)，不会有咔哒声；
- 只解码、编码一次，不用先切小段再 concat(那样接缝处时间戳和关键帧都容易出问题)；
- 出片后核对时长，写出 <输出>.cuts.json：每段来自哪条素材(source)、在素材与成片里的起止(在成片上加字幕、花字时
  换算时间用，subs make --timeline 可以直接读)，以及每个接缝前后 20 毫秒的音量。接缝比本片停顿处的电平高出很多
  (阈值按本片自己的响度算)，说明可能切在字中间，用 listen 听那几处；整段音乐、环境声上的接缝不会因为「有声音」就被报。

可变帧率的素材(手机录像、录屏、部分直播录像)自动按它自己的帧率(取标准值，如 30、60)转成恒定帧率再剪，
stderr 会说一句；带旋转标记的竖拍素材按转正后的画面算。纯音频(mp3、wav、m4a…，带封面图的 mp3 也算)照样剪、照样拼；
声音编码按输出的扩展名选(.mp3 → mp3，.wav → PCM，.m4a/.mp4 → AAC，.flac、.opus/.ogg 各用各的)，输出写成纯音频
格式时只出声音。
"""
import argparse
import json
import math
import os
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

import numpy as np

SR = 48000  # 声音按这个采样率处理与输出
# 可变帧率转恒定帧率时取的标准帧率
STD_RATES = [(24000, 1001), (24, 1), (25, 1), (30000, 1001), (30, 1), (48, 1), (50, 1), (60000, 1001), (60, 1),
             (100, 1), (120000, 1001), (120, 1)]
# 按输出扩展名选声音编码；AUDIO_ONLY 里的格式只出声音
AUDIO_CODEC = {".mp3": ["-c:a", "libmp3lame", "-b:a", "192k"], ".wav": ["-c:a", "pcm_s16le"], ".flac": ["-c:a", "flac"],
               ".opus": ["-c:a", "libopus", "-b:a", "160k"], ".ogg": ["-c:a", "libopus", "-b:a", "160k"]}
AUDIO_ONLY = {".mp3", ".wav", ".flac", ".opus", ".ogg", ".m4a", ".aac"}
# 画面硬切、声音过渡的几项(写在接缝后面那一段上，见文件开头)
AUDIO_KEYS = ("audio_xfade", "l_cut", "j_cut")


def _ratio(s):
    try:
        num, den = (s or "0/0").split("/")
        return (int(num), int(den)) if int(num) > 0 and int(den) > 0 else None
    except ValueError:
        return None


def frame_rate(src, v, dur):
    """(帧率分数, 是否可变帧率)。r_frame_rate 与 avg_frame_rate 一致、帧数也等于时长 × 帧率，就是恒定帧率；否则读每帧
    时间戳(只读包头；mkv/webm 的 avg_frame_rate 是标称值，可变帧率也和 r_frame_rate 一样，要靠帧数和时间戳看出来)：
    间隔基本相同 → 恒定，用平均帧率；忽长忽短 → 可变，取最接近最密处帧率(且不低于它)的标准帧率。"""
    r, a = _ratio(v.get("r_frame_rate")), _ratio(v.get("avg_frame_rate"))
    n = int(v.get("nb_frames") or 0)
    if r and a and abs(r[0] / r[1] - a[0] / a[1]) <= r[0] / r[1] * 0.002 and abs(n - dur * r[0] / r[1]) <= max(2, n * 0.01):
        return r, False
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=pts_time",
                          "-of", "csv=p=0", src], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    pts = []
    for x in out.replace(",", " ").split():
        try:
            pts.append(float(x))
        except ValueError:
            pass
    d = np.diff(sorted(pts))
    d = d[d > 1e-6]
    if len(d) < 3:
        return a or r or (30, 1), False
    med = float(np.median(d))
    if np.mean(np.abs(d - med) > max(0.0015, med * 0.02)) < 0.02:
        return a or r, False
    peak = 1 / float(np.percentile(d, 10))
    ok = [x for x in STD_RATES if x[0] / x[1] >= peak * 0.98] or STD_RATES[-1:]
    return min(ok, key=lambda x: abs(x[0] / x[1] - peak)), True


def probe(src):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "stream=codec_type,r_frame_rate,avg_frame_rate,nb_frames,width,height,sample_aspect_ratio,"
                          "start_time,channels:stream_side_data=rotation:stream_tags=rotate"
                          ":stream_disposition=attached_pic:format=duration,start_time", "-of", "json", src],
                         capture_output=True, text=True, encoding="utf-8", errors="replace", check=True).stdout
    d = json.loads(out)
    # mp3、m4a 里的封面图也是一路「视频」(attached_pic)，不算画面
    video = next((s for s in d["streams"] if s.get("codec_type") == "video"
                  and not (s.get("disposition") or {}).get("attached_pic")), None)
    audio = next((s for s in d["streams"] if s.get("codec_type") == "audio"), None)
    dur = float(d.get("format", {}).get("duration") or 0)
    fps, vfr = frame_rate(src, video, dur) if video else (None, False)
    info = {"duration": dur, "fps": fps, "vfr": vfr, "audio": audio is not None,
            "start": float(d.get("format", {}).get("start_time") or 0)}
    # 下面几项只在按给定顺序拼(几条素材统一规格)时用到
    if video:
        w, h = int(video.get("width") or 0), int(video.get("height") or 0)
        sar = _ratio((video.get("sample_aspect_ratio") or "1:1").replace(":", "/")) or (1, 1)
        rot = next((int(float(x.get("rotation", 0))) for x in video.get("side_data_list") or [] if "rotation" in x),
                   int(float((video.get("tags") or {}).get("rotate", 0))))
        dw = w * sar[0] / sar[1]  # 非方形像素按显示比例算
        if abs(rot) % 180 == 90:  # ffmpeg 解码时按旋转标记转正
            dw, h = h, dw
        info.update(size=(int(round(dw)), h), sar=sar, rotated=abs(rot) % 180 == 90,
                    vstart=float(video.get("start_time") or 0))
    if audio:
        info.update(channels=int(audio.get("channels") or 2), astart=float(audio.get("start_time") or 0))
    return info


def parse_ranges(text):
    out = []
    for part in text.replace("，", ",").split(","):
        part = part.strip()
        if not part:
            continue
        a, b = part.split("-", 1)
        out.append([float(a), float(b)])
    return out


def keep_intervals(info, keep=None, remove=None):
    """要保留的时间段(秒)，按帧边界对齐、合并相邻的、去掉空段。"""
    dur = info["duration"]
    if remove is not None:
        cuts = sorted([max(0.0, float(r[0])), min(dur, float(r[1]))] for r in remove)
        keep, cur = [], 0.0
        for a, b in cuts:
            if b <= a:
                continue
            if a > cur:
                keep.append([cur, a])
            cur = max(cur, b)
        if cur < dur:
            keep.append([cur, dur])
    fps = info["fps"]
    snap = (lambda t: round(t * fps[0] / fps[1]) * fps[1] / fps[0]) if fps else (lambda t: round(t * SR) / SR)
    out = []
    for a, b in sorted([float(k[0]), float(k[1])] for k in keep):
        a, b = snap(max(0.0, a)), snap(min(dur, b))
        if b - a <= 1e-6:
            continue
        if out and a <= out[-1][1] + 1e-6:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    if not out:
        sys.exit("cut.py: 删完什么都不剩了")
    return out


def build(src, dst, info, keeps, fade, crf):
    fps = info["fps"]
    parts, maps = [], []
    if fps:
        num, den = fps
        # 画面：按帧号挑帧(只解码一遍，不缓存)，再按帧号排时间戳。可变帧率先用 fps 滤镜按时间取成恒定帧率，帧号才对得上时间。
        sel = "+".join("between(n,%d,%d)" % (round(a * num / den), round(b * num / den) - 1) for a, b in keeps)
        cfr = "fps=%d/%d," % fps if info["vfr"] else ""
        parts.append("[0:v]%sselect='%s',setpts=N/(%d/%d)/TB[v]" % (cfr, sel, num, den))
        maps += ["-map", "[v]"]
    if info["audio"]:
        n = len(keeps)
        chains = ["[0:a]aresample=%d,asplit=%d%s" % (SR, n, "".join("[s%d]" % i for i in range(n)))]
        for i, (a, b) in enumerate(keeps):
            f = min(fade, (b - a) / 2)
            c = "[s%d]atrim=start_sample=%d:end_sample=%d,asetpts=PTS-STARTPTS" % (i, round(a * SR), round(b * SR))
            if f > 0:
                # 片头不淡入、片尾不淡出，只处理拼接处。
                if i > 0:
                    c += ",afade=t=in:d=%.4f:curve=qsin" % f
                if i < n - 1:
                    c += ",afade=t=out:st=%.6f:d=%.4f:curve=qsin" % (b - a - f, f)
            chains.append(c + "[c%d]" % i)
        chains.append("".join("[c%d]" % i for i in range(n)) + "concat=n=%d:v=0:a=1[a]" % n)
        parts.append(";".join(chains))
        maps += ["-map", "[a]"]
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-filter_complex", ";".join(parts)] + maps
    ext = os.path.splitext(dst)[1].lower()
    if fps:
        cmd += ["-c:v", "libx264", "-crf", str(crf), "-pix_fmt", "yuv420p", "-r", "%d/%d" % fps]
    if info["audio"]:
        cmd += AUDIO_CODEC.get(ext, ["-c:a", "aac", "-b:a", "192k"]) + ["-ar", str(SR)]
    if ext in (".mp4", ".m4a", ".mov", ".m4v"):
        cmd += ["-movflags", "+faststart"]
    cmd += [dst]
    subprocess.run(cmd, check=True)


def parse_segments(tokens, src):
    """--segments 的每一项 → [{"src", "start", "end"}]，按写的顺序。「素材@时间段」按最后一个 @ 拆开(时间段里没有 @，
    文件名里有冒号、逗号、@ 都不会拆错)；只写时间段的用位置参数里的素材。"""
    items = []
    for tok in tokens:
        path, rng = tok.rsplit("@", 1) if "@" in tok else (None, tok)
        try:
            ranges = parse_ranges(rng)
        except ValueError:
            ranges = []
        if not ranges:
            sys.exit("cut.py: --segments 的 %r 不是「素材@时间段」或「时间段」(例：src/b.mp4@0-2,6-7.5 或 3.2-5)；"
                     "输入、输出两个位置参数要写在 --segments 前面" % tok)
        items.append((tok, path, ranges))
    out = []
    for tok, path, ranges in items:
        if not (path or src):
            sys.exit("cut.py: %r 没写素材，命令行上也没给输入素材" % tok)
        out += [{"src": path or src, "start": a, "end": b} for a, b in ranges]
    return out


def plan_segments(raw, src):
    """plan 里的 "segments"：{"src"?, "start", "end", "fit"?} 或 [start, end, 原因?]。"""
    out = []
    for i, x in enumerate(raw):
        if isinstance(x, dict):
            seg = {"src": x.get("src") or x.get("source") or src, "start": x["start"], "end": x["end"]}
            if x.get("fit"):
                seg["fit"] = x["fit"]
            if x.get("dissolve"):
                seg["dissolve"] = float(x["dissolve"])
            for k in AUDIO_KEYS:
                if x.get(k):
                    seg[k] = float(x[k])
        else:
            seg = {"src": src, "start": x[0], "end": x[1]}
        if not seg["src"]:
            sys.exit("cut.py: segments 第 %d 段没写 src，命令行上也没给输入素材" % (i + 1))
        out.append(seg)
    return out


def order_segments(segs, infos, rate):
    """按给定顺序的段：对齐到成片的帧边界(纯音频按采样)、截到素材时长以内、去掉空段；同一条素材首尾相接的相邻两段
    并成一段(本来就连着，不必有接缝；要叠化的不并)。不排序、不去重，同一段写两次就出现两次。叠化时长也按帧取整，
    取整后为 0 的按硬切。"""
    snap = (lambda t: round(t * rate[0] / rate[1]) * rate[1] / rate[0]) if rate else (lambda t: round(t * SR) / SR)
    out = []
    for i, s in enumerate(segs):
        dur = infos[s["src"]]["duration"]
        a, b = snap(max(0.0, float(s["start"]))), snap(min(dur, float(s["end"])))
        if b - a <= 1e-6:
            print("cut.py: 第 %d 段 %s %.3f-%.3f 是空的(或超出素材 %.2fs)，跳过" % (i + 1, s["src"], float(s["start"]),
                                                                       float(s["end"]), dur), file=sys.stderr)
            continue
        d = snap(float(s.get("dissolve") or 0)) if out else 0.0
        if out and not d and out[-1]["src"] == s["src"] and out[-1].get("fit") == s.get("fit") and abs(out[-1]["end"] - a) <= 1e-6:
            out[-1]["end"] = b
            continue
        seg = dict(s, start=a, end=b)
        seg.pop("dissolve", None)
        if not out:  # 第一段前面没有接缝
            for key in AUDIO_KEYS:
                seg.pop(key, None)
        if d > 1e-6 and any(seg.get(key) for key in AUDIO_KEYS):
            sys.exit("cut.py: 第 %d 段同时写了叠化和 %s：叠化的接缝声音已经交叉淡化"
                     % (i + 1, "/".join(key for key in AUDIO_KEYS if seg.get(key))))
        if d > 1e-6:
            if d >= min(b - a, out[-1]["end"] - out[-1]["start"]) - 1e-6:
                sys.exit("cut.py: 第 %d 段的叠化 %.3fs 不短于它或前一段的长度(%.3fs / %.3fs)"
                         % (i + 1, d, b - a, out[-1]["end"] - out[-1]["start"]))
            seg["dissolve"] = d
        out.append(seg)
    if not out:
        sys.exit("cut.py: 一段都没有")
    return out


def audio_windows(segs, infos, rate):
    """每个接缝(第 g 段之前)的声音过渡区 (pre, post, 要的 pre, 要的 post)：切点前 pre 秒起这一段的声音就进来(取它入点之前
    的余量)，前一段的声音延到切点后 post 秒(取它出点之后的余量)，两者在 [切点-pre, 切点+post] 里交叉淡化；第 0 项是 0。
    要的时长按帧(纯音频按采样)取整。余量、段长不够时缩短：pre 不超过这一段入点之前有的、post 不超过前一段出点之后有的；
    一段里开头的过渡区、结尾的过渡区和叠化加起来不超过这一段的长度(超了按比例缩)，缩过的向下取整。"""
    step = rate[1] / rate[0] if rate else 1.0 / SR
    down = lambda t: math.floor(t / step + 1e-6) * step if t > 0 else 0.0
    near = lambda t: round(t / step) * step
    n = len(segs)
    want = [(0.0, 0.0)]
    for g in range(1, n):
        s = segs[g]
        x = float(s.get("audio_xfade") or 0)
        want.append((near(float(s.get("j_cut") or 0) + x / 2), near(float(s.get("l_cut") or 0) + x / 2)))
    pre, post = [w[0] for w in want], [w[1] for w in want]
    for g in range(1, n):
        a, b = segs[g - 1], segs[g]
        if not (infos[a["src"]]["audio"] or infos[b["src"]]["audio"]):
            pre[g] = post[g] = 0.0
            continue
        pre[g] = min(pre[g], b["start"], a["end"] - a["start"])
        post[g] = min(post[g], max(0.0, infos[a["src"]]["duration"] - a["end"]), b["end"] - b["start"])
    # 第 k 段里：开头是接缝 k 的叠化和 post，结尾是接缝 k+1 的 pre 和叠化
    for k in range(n):
        dis = segs[k].get("dissolve", 0.0) + (segs[k + 1].get("dissolve", 0.0) if k + 1 < n else 0.0)
        room = segs[k]["end"] - segs[k]["start"] - dis - step
        p0, p1 = post[k] if k else 0.0, pre[k + 1] if k + 1 < n else 0.0
        if p0 + p1 > room:
            f = max(0.0, room) / (p0 + p1)
            if k:
                post[k] = p0 * f
            if k + 1 < n:
                pre[k + 1] = p1 * f
    out = [(0.0, 0.0, 0.0, 0.0)]
    for g in range(1, n):
        # 没缩的就是要的(已按帧取整)；缩过的向下取整，免得又超出余量
        p = want[g][0] if pre[g] >= want[g][0] - 1e-9 else down(pre[g])
        q = want[g][1] if post[g] >= want[g][1] - 1e-9 else down(post[g])
        out.append((p, q) + want[g])
        if p + q > 0 or sum(want[g]) > 0:
            if p < want[g][0] - 1e-3 or q < want[g][1] - 1e-3:
                print("cut.py: 第 %d 处接缝(%s %.2f → %s %.2f)的声音过渡要切点前 %.3fs、后 %.3fs，素材余量或段长只够"
                      "前 %.3fs、后 %.3fs，按后者做" % (g, segs[g - 1]["src"], segs[g - 1]["end"], segs[g]["src"],
                                                    segs[g]["start"], want[g][0], want[g][1], p, q), file=sys.stderr)
    return out


def fit_chain(info, size, fit, pad, label):
    """把一条素材的画面放进成片画幅的滤镜(接在 [label] 后面，输出 [label]f)。比例相同只缩放；不同时 contain 整张放进去、
    空处垫模糊放大的同一画面或纯色，cover 放大裁掉多的。"""
    W, H = size
    pre = "scale=trunc(iw*sar/2)*2:ih,setsar=1," if info["sar"][0] != info["sar"][1] else ""
    sw, sh = info["size"]
    if (sw, sh) == (W, H):
        return "[%s]%snull[%sf]" % (label, pre, label)
    if abs(sw * H - sh * W) <= max(W, H):  # 比例一样，只差大小
        return "[%s]%sscale=%d:%d,setsar=1[%sf]" % (label, pre, W, H, label)
    if fit == "cover":
        return "[%s]%sscale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,setsar=1[%sf]" % (label, pre, W, H, W, H, label)
    fg = "scale=%d:%d:force_original_aspect_ratio=decrease:force_divisible_by=2,setsar=1" % (W, H)
    if pad != "blur":
        return "[%s]%s%s,pad=%d:%d:(ow-iw)/2:(oh-ih)/2:color=%s[%sf]" % (label, pre, fg, W, H, pad, label)
    # 模糊底：先缩到 1/8 再模糊再放大，省时间，看起来一样
    bw, bh = max(2, W // 16 * 2), max(2, H // 16 * 2)
    return ("[{l}]{pre}split[{l}a][{l}b];[{l}a]scale={bw}:{bh}:force_original_aspect_ratio=increase,crop={bw}:{bh},"
            "gblur=sigma=3,scale={W}:{H},setsar=1[{l}g];[{l}b]{fg}[{l}c];[{l}g][{l}c]overlay=(W-w)/2:(H-h)/2[{l}f]"
            ).format(l=label, pre=pre, bw=bw, bh=bh, W=W, H=H, fg=fg)


def layout(n):
    return {1: "mono", 2: "stereo", 6: "5.1", 8: "7.1"}.get(n, "stereo")


def build_segments(dst, segs, infos, out, fade, crf, wins):
    """按给定顺序拼。同一条素材里连续、往后走的几段算一组(run)，一组一个输入：画面像 --keep 那样按帧号挑帧，声音按采样取；
    各组各自统一到成片规格，再按顺序 concat。组的起点离素材开头远时用 -ss 先跳到它前面几秒(-copyts 保住原时间戳，
    挑帧、取采样仍按素材自己的时间轴算)，长素材里取后面的段不必从头解码。

    要叠化的段另起一组。没有叠化的相邻几组画面照旧一个 concat 拼成一块；块与块之间画面用 xfade，起点按前面各块已知的
    帧数算(不看容器时长：素材的音轨常比画面长几十毫秒)。
    声音每段一块：取这一段的采样，再加上两头声音过渡区要的余量(入点前 pre、出点后 post，见 audio_windows)，采样数钉死。
    接缝处没有重叠的直接 concat(两边各淡化 fade 秒防爆音)；叠化或声音过渡的接缝用 acrossfade 重叠，重叠的采样数
    正好等于叠化时长或 pre + post，所以声音总长和画面一样，每段的声音也都还对着它自己的画面。"""
    runs = []
    for g, s in enumerate(segs):
        r = runs[-1] if runs else None
        if r and not s.get("dissolve") and r["src"] == s["src"] and r["fit"] == s.get("fit") and s["start"] >= r["segs"][-1][1] - 1e-6:
            r["segs"].append((s["start"], s["end"]))
        else:
            runs.append({"src": s["src"], "fit": s.get("fit"), "segs": [(s["start"], s["end"])], "dissolve": s.get("dissolve", 0.0),
                         "g0": g})
    fps, size, chl = out["fps"], out["size"], out["layout"]
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-copyts"]
    parts, vcat = [], []
    blocks = []  # 画面：[(块里的 [v] 标签, 块的帧数, 和前一块叠化的秒数)]
    nseg = len(segs)
    # 每个接缝声音重叠的采样数：叠化按叠化时长，声音过渡按 pre + post，硬切为 0
    xs = [0] + [round(segs[g]["dissolve"] * SR) if segs[g].get("dissolve") else round(wins[g][0] * SR) + round(wins[g][1] * SR)
                for g in range(1, nseg)]
    pieces = []  # 每段声音的标签
    for i, r in enumerate(runs):
        info = infos[r["src"]]
        g0 = r["g0"]
        lo = r["segs"][0][0] - wins[g0][0] + min(info.get("vstart", 1e9), info.get("astart", 1e9)) - info["start"] - 3.0
        if info["fps"] and lo > 0:  # 纯音频(mp3 等)跳转后时间戳是估的，不跳，从头解码(音频解码很快)
            cmd += ["-ss", "%.6f" % lo]
        cmd += ["-i", r["src"]]
        nfr = [round(b * fps[0] / fps[1]) - round(a * fps[0] / fps[1]) for a, b in r["segs"]] if fps else []
        if fps:
            if info["fps"]:
                num, den = info["fps"]
                base = round(info["vstart"] * num / den) * den / num if info["vfr"] else info["vstart"]
                sel = "+".join("between(t,%.6f,%.6f)" % (base + (round(a * num / den) - 0.5) * den / num,
                                                          base + (max(round(b * num / den), round(a * num / den) + 1) - 0.5) * den / num)
                               for a, b in r["segs"])
                cfr = "fps=%d/%d," % info["fps"] if info["vfr"] else ""
                parts.append("[%d:v]%sselect='%s',setpts=N/(%d/%d)/TB[r%d]" % (i, cfr, sel, num, den, i))
                parts.append(fit_chain(info, size, r["fit"] or out["fit"], out["pad"], "r%d" % i))
                conv = "fps=%d/%d," % fps if info["fps"] != fps else ""
                # 帧数钉死成按成片帧率算的帧数：换帧率、素材末尾差一两帧时都不会和声音错开
                parts.append("[r%df]%stpad=stop=-1:stop_mode=clone,trim=end_frame=%d,format=yuv420p[v%d]" % (i, conv, sum(nfr), i))
            else:  # 纯音频素材放进有画面的成片：黑场
                parts.append("color=c=black:s=%dx%d:r=%d/%d,trim=end_frame=%d,setsar=1,format=yuv420p[v%d]"
                             % (size[0], size[1], fps[0], fps[1], sum(nfr), i))
            if r["dissolve"] or not blocks:
                blocks.append([[], 0, r["dissolve"]])
            blocks[-1][0].append("[v%d]" % i)
            blocks[-1][1] += sum(nfr)
        if chl:
            n = len(r["segs"])
            if info["audio"]:
                parts.append("[%d:a]aresample=%d,aformat=sample_rates=%d:channel_layouts=%s,asplit=%d%s"
                             % (i, SR, SR, chl, n, "".join("[s%d_%d]" % (i, j) for j in range(n))))
            a0 = round(info.get("astart", 0.0) * SR)
            for j, (a, b) in enumerate(r["segs"]):
                g = g0 + j
                pre = round(wins[g][0] * SR)
                post = round(wins[g + 1][1] * SR) if g + 1 < nseg else 0
                # 采样数钉死：段尾按帧取整后可能超出素材音轨几十毫秒，补静音补齐，重叠处才不会错开
                ns = round(b * SR) - round(a * SR) + pre + post
                if info["audio"]:
                    c = ("[s%d_%d]atrim=start_pts=%d:end_pts=%d,asetpts=PTS-STARTPTS,apad=whole_len=%d,atrim=end_sample=%d"
                         % (i, j, a0 + round(a * SR) - pre, a0 + round(b * SR) + post, ns, ns))
                    f = min(fade, (b - a) / 2)
                    if f > 0:  # 硬切的接缝两边短淡化防爆音；片头不淡入、片尾不淡出；重叠的接缝由 acrossfade 过渡
                        if g > 0 and not xs[g]:
                            c += ",afade=t=in:d=%.4f:curve=qsin" % f
                        if g < nseg - 1 and not xs[g + 1]:
                            c += ",afade=t=out:st=%.6f:d=%.4f:curve=qsin" % (ns / SR - f, f)
                else:  # 没有声音的素材：补静音
                    c = "anullsrc=r=%d:cl=%s,atrim=end_sample=%d" % (SR, chl, ns)
                parts.append(c + "[p%d]" % g)
                pieces.append("[p%d]" % g)
    # 画面：每块里各组一个 concat；块之间按顺序叠化
    if fps:
        cur_v, vlen = None, 0  # vlen：已拼好的画面帧数
        for b, (labels, nf, d) in enumerate(blocks):
            # 叠化的两路时间基要一样：块的输出统一成成片帧率的时间基
            parts.append("".join(labels) + "concat=n=%d:v=1:a=0,settb=%d/%d[bv%d]" % (len(labels), fps[1], fps[0], b))
            if cur_v is None:
                cur_v, vlen = "[bv%d]" % b, nf
                continue
            nd = round(d * fps[0] / fps[1])
            parts.append("%s[bv%d]xfade=transition=fade:duration=%.6f:offset=%.6f[xv%d]"
                         % (cur_v, b, nd * fps[1] / fps[0], (vlen - nd) * fps[1] / fps[0], b))
            cur_v, vlen = "[xv%d]" % b, vlen + nf - nd
        parts.append("%snull[v]" % cur_v)
    # 声音：不重叠的相邻几段一个 concat；重叠的接缝 acrossfade
    if chl:
        ablocks = []
        for g, p in enumerate(pieces):
            if g == 0 or xs[g]:
                ablocks.append([[p], xs[g]])
            else:
                ablocks[-1][0].append(p)
        cur_a = None
        for b, (labels, x) in enumerate(ablocks):
            parts.append("".join(labels) + ("concat=n=%d:v=0:a=1[ab%d]" % (len(labels), b) if len(labels) > 1 else "anull[ab%d]" % b))
            if cur_a is None:
                cur_a = "[ab%d]" % b
                continue
            parts.append("%s[ab%d]acrossfade=ns=%d:c1=qsin:c2=qsin[xa%d]" % (cur_a, b, x, b))
            cur_a = "[xa%d]" % b
        parts.append("%sanull[a]" % cur_a)
    cmd += ["-filter_complex", ";".join(parts)]
    ext = os.path.splitext(dst)[1].lower()
    if fps:
        cmd += ["-map", "[v]", "-c:v", "libx264", "-crf", str(crf), "-pix_fmt", "yuv420p", "-r", "%d/%d" % fps]
    if chl:
        cmd += ["-map", "[a]"] + AUDIO_CODEC.get(ext, ["-c:a", "aac", "-b:a", "192k"]) + ["-ar", str(SR)]
    if ext in (".mp4", ".m4a", ".mov", ".m4v"):
        cmd += ["-movflags", "+faststart"]
    cmd += [dst]
    subprocess.run(cmd, check=True)
    return len(runs)


def _db(seg):
    rms = float(np.sqrt(np.mean(seg.astype(np.float64) ** 2))) / 32768 if len(seg) else 0.0
    return 20 * math.log10(rms) if rms > 0 else -120.0


def seam_levels(dst, keeps, quiet=(), bounds=None):
    """每个接缝前后 20ms 的音量(dBFS，取前后两侧里大的那个)，和判「偏响」的阈值。

    阈值按本片自己的响度算：全片切成 20ms 一帧，第 10 百分位当背景(停顿、底噪、垫着的音乐)，第 90 百分位当常见电平；
    接缝要比背景高出两者差距的 60% 且至少 10 dB 才算偏响(不低于 -60 dBFS)。人声里切在字中间接近常见电平，会报；
    切在停顿里接近背景，不报；持续的音乐、环境声起伏小，接缝落在哪都高不出背景多少，不报。
    quiet 是成片里补的静音段(没有声音的素材)，不算进响度统计，否则背景被拉到 -120 dB，每个接缝都会被报。
    bounds 是各接缝在成片里的时刻(有叠化时由调用方给；None 的接缝不量)，缺省按各段首尾相接算。"""
    out, t = [], 0.0
    if bounds is None:
        bounds = []
        for a, b in keeps[:-1]:
            t += b - a
            bounds.append(t)
    if not bounds:
        return [], None
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", dst, "-vn", "-ac", "1", "-ar", "16000",
                          "-f", "s16le", "-"], capture_output=True).stdout
    pcm = np.frombuffer(raw[: len(raw) // 2 * 2], np.int16)
    n = len(pcm)
    w = 320  # 20ms @16k
    frames = [_db(pcm[i:i + w]) for i in range(0, n - w + 1, w)
              if not any(lo * 16000 <= i + w / 2 < hi * 16000 for lo, hi in quiet)]
    if len(frames) >= 10:
        bg, hi = np.percentile(frames, 10), np.percentile(frames, 90)
        thr = round(float(max(bg + 10, bg + 0.6 * (hi - bg), -60)), 1)
    else:
        thr = -35.0
    for x in bounds:
        if x is None:
            out.append(None)
            continue
        i = int(round(x * 16000))
        levels = [_db(pcm[max(0, lo):max(0, min(n, hi))]) for lo, hi in ((i - w, i), (i, i + w)) if min(n, hi) > max(0, lo)]
        out.append(round(max(levels), 1) if levels else None)
    return out, thr


def parse_rate(text):
    """'30'、'29.97'、'30000/1001' → 帧率分数；29.97、23.976 这类取标准的 NTSC 分数。"""
    if "/" in text:
        r = _ratio(text)
    else:
        x = float(text)
        r = min(STD_RATES, key=lambda q: abs(q[0] / q[1] - x))
        if abs(r[0] / r[1] - x) > 0.01:
            r = (round(x * 1000), 1000) if x != int(x) else (int(x), 1)
    if not r:
        sys.exit("cut.py: --fps %r 看不懂" % text)
    return r


def finish(dst, segs, audio, quiet=(), overlaps=None, wins=None):
    """segs：[(素材, 起, 止)]；quiet：成片里补静音的那几段(成片时间)；overlaps：每段和前一段叠化的秒数(没有就是 0)；
    wins：每段和前一段之间的声音过渡 (pre, post, 要的 pre, 要的 post)，见 audio_windows。
    核对时长、写 <输出>.cuts.json、算接缝音量；返回 (成片时长, 应有时长, 报告)。"""
    got = probe(dst)["duration"]
    overlaps = overlaps or [0.0] * len(segs)
    wins = wins or [(0.0, 0.0, 0.0, 0.0)] * len(segs)
    want = sum(b - a for _, a, b in segs) - sum(overlaps)
    rows, t = [], 0.0
    for (src, a, b), d in zip(segs, overlaps):
        t -= d
        rows.append({"source": src, "source_start": round(a, 6), "source_end": round(b, 6), "output_start": round(t, 6),
                     "output_end": round(t + b - a, 6)})
        if d:
            rows[-1]["dissolve"] = round(d, 6)
        t += b - a
    # 叠化、声音过渡处是渐变过渡，不量接缝音量
    bounds = [None if overlaps[i + 1] or wins[i + 1][0] or wins[i + 1][1] else rows[i]["output_end"] for i in range(len(rows) - 1)]
    levels, thr = seam_levels(dst, [(a, b) for _, a, b in segs], quiet, bounds) if audio else ([], None)
    srcs = list(dict.fromkeys(src for src, _, _ in segs))
    report = {"source": srcs[0], "output": dst}
    if len(srcs) > 1:
        report["sources"] = srcs
    else:
        report["source_duration"] = round(probe(srcs[0])["duration"], 3)
    report.update({"output_duration": round(got, 3), "expected_duration": round(want, 3), "seam_loud_db": thr,
                   "segments": rows,
                   "seams": [dict({"output_time": rows[i + 1]["output_start"] if overlaps[i + 1] else rows[i]["output_end"],
                                   "source_cut": [rows[i]["source_end"], rows[i + 1]["source_start"]],
                                   "level_db": levels[i] if i < len(levels) else None},
                                  **({"dissolve": round(overlaps[i + 1], 6)} if overlaps[i + 1] else {}),
                                  **seam_audio(wins[i + 1]))
                             for i in range(len(rows) - 1)]})
    with open(dst + ".cuts.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    return got, want, report


def seam_audio(w):
    """.cuts.json 里一个接缝的声音过渡：audio_window 是声音交叉淡化的起止(相对切点的秒数)，要的比做的长时另记 audio_requested。"""
    pre, post, want_pre, want_post = w
    out = {}
    if pre or post:
        out["audio_window"] = [round(-pre, 6), round(post, 6)]
    if want_pre - pre > 1e-3 or want_post - post > 1e-3:
        out["audio_requested"] = [round(-want_pre, 6), round(want_post, 6)]
    return out


def warn_seams(report):
    thr, rows = report["seam_loud_db"], report["segments"]
    many = "sources" in report
    loud = [(i, s) for i, s in enumerate(report["seams"]) if s["level_db"] is not None and thr is not None and s["level_db"] > thr]
    if loud:
        fmt = (lambda i, s: "%.2fs(%s %.2f→%s %.2f，%.0f dB)" % (s["output_time"], rows[i]["source"], s["source_cut"][0],
                                                               rows[i + 1]["source"], s["source_cut"][1], s["level_db"])) if many else \
              (lambda i, s: "%.2fs(原片 %.2f→%.2f，%.0f dB)" % (s["output_time"], s["source_cut"][0], s["source_cut"][1], s["level_db"]))
        print("cut.py: 这些接缝处比本片的停顿响得多(高于 %.0f dB，可能切在字中间)，用 listen 听一下：" % thr +
              "、".join(fmt(i, s) for i, s in loud[:12]))


def main():
    ap = argparse.ArgumentParser(description="按时间段剪(见文件开头)")
    ap.add_argument("src", nargs="?", help="输入素材(--segments / plan 里每段都写了素材时可省)")
    ap.add_argument("dst", nargs="?", help="输出")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--keep", help="保留的时间段：'0-3.7,3.9-6.2'(秒)")
    g.add_argument("--remove", help="删掉的时间段：'12.3-12.86,20.1-20.5'(秒)")
    g.add_argument("--segments", nargs="+", help="按这个顺序取段：3.2-5 src/b.mp4@0-2,6-7.5 3.2-4(见文件开头)")
    g.add_argument("--plan", help="JSON：{\"keep\": [[a,b,原因?],...]}、{\"remove\": [...]} 或 {\"segments\": [...]}")
    ap.add_argument("--fade", type=float, default=0.012, help="接缝两侧的声音淡化秒数，缺省 0.012")
    ap.add_argument("--dissolve", type=float, default=0.0, help="每个接缝都叠化这么多秒(画面和声音一起)；只要某几处叠化写在 plan 里")
    ap.add_argument("--audio-xfade", type=float, default=0.0,
                    help="每个硬切的接缝声音都以切点为中心交叉淡化这么多秒(画面照样硬切)；只要某几处写在 plan 里")
    ap.add_argument("--crf", type=int, default=18)
    ap.add_argument("--size", help="成片画幅 宽x高，缺省取第一段素材的(只用于按顺序拼，见文件开头)")
    ap.add_argument("--fps", help="成片帧率，缺省取第一段素材的")
    ap.add_argument("--fit", choices=["contain", "cover"], default="contain", help="比例不同的素材怎么放进画面，缺省 contain")
    ap.add_argument("--pad", default="blur", help="contain 空出来的地方：blur(缺省，同一画面模糊放大)或颜色 black、#202020")
    o = ap.parse_intermixed_args()
    if o.dst is None and o.src:  # 只给了一个位置参数：它是输出
        o.src, o.dst = None, o.src
    if not o.dst:
        sys.exit("cut.py: 要给输出文件。输入、输出两个位置参数写在 --segments 前面：cut.py [src/a.mp4] out/b.mp4 --segments ...")
    plan = json.load(open(o.plan, encoding="utf-8")) if o.plan else {}
    if o.segments or plan.get("segments") is not None:
        if plan.get("keep") is not None or plan.get("remove") is not None:
            sys.exit("cut.py: plan 里 segments 和 keep/remove 只能写一种")
        segs = parse_segments(o.segments, o.src) if o.segments else plan_segments(plan["segments"], o.src)
    else:
        if not o.src:
            sys.exit("cut.py: --keep / --remove 要给输入素材：cut.py src/a.mp4 out/b.mp4 --keep ...")
        segs = None
    if o.dissolve and o.audio_xfade:
        sys.exit("cut.py: --dissolve 和 --audio-xfade 只能给一个：叠化的接缝声音已经交叉淡化")
    if segs is None and not (o.size or o.fps or o.dissolve or o.audio_xfade):
        run_keep(o, plan)
    else:
        run_segments(o, segs)


def run_keep(o, plan):
    """--keep / --remove：一条素材，按时间先后保留。"""
    info = probe(o.src)
    if os.path.splitext(o.dst)[1].lower() in AUDIO_ONLY:
        info["fps"] = None  # 输出是纯音频格式：只出声音
    elif info["vfr"]:
        print("cut.py: %s 是可变帧率，按 %.3g fps 转成恒定帧率再剪(时长不变)" % (o.src, info["fps"][0] / info["fps"][1]),
              file=sys.stderr)
    if not info["audio"] and not info["fps"]:
        sys.exit("cut.py: %s 里没有能剪的画面或声音" % o.src)
    if o.plan:
        keep, remove = plan.get("keep"), plan.get("remove")
    else:
        keep = parse_ranges(o.keep) if o.keep else None
        remove = parse_ranges(o.remove) if o.remove else None
    keeps = keep_intervals(info, keep=keep, remove=remove)
    os.makedirs(os.path.dirname(os.path.abspath(o.dst)), exist_ok=True)
    build(o.src, o.dst, info, keeps, o.fade, o.crf)
    got, want, report = finish(o.dst, [(o.src, a, b) for a, b in keeps], info["audio"])
    print("cut.py: %d 段 → %s，%.2fs(原片 %.2fs，删掉 %.2fs)；对照表在 %s.cuts.json" % (
        len(keeps), o.dst, got, info["duration"], info["duration"] - want, o.dst))
    if abs(got - want) > 0.1:
        print("cut.py: 注意：成片 %.3fs，按区间应是 %.3fs" % (got, want))
    warn_seams(report)


def run_segments(o, segs):
    """按给定顺序拼，可以跨素材；--keep / --remove 加了 --size / --fps 时也走这里(先按时间排好再拼)。"""
    srcs = list(dict.fromkeys([s["src"] for s in segs] if segs else [o.src]))
    for src in srcs:
        if not os.path.exists(src):
            sys.exit("cut.py: 找不到素材 %s" % src)
    infos = {src: probe(src) for src in srcs}
    if segs is None:  # --keep / --remove 带了 --size / --fps
        plan = json.load(open(o.plan, encoding="utf-8")) if o.plan else {}
        keep = plan.get("keep") if o.plan else parse_ranges(o.keep) if o.keep else None
        remove = plan.get("remove") if o.plan else parse_ranges(o.remove) if o.remove else None
        segs = [{"src": o.src, "start": a, "end": b} for a, b in keep_intervals(infos[o.src], keep=keep, remove=remove)]
    audio_only = os.path.splitext(o.dst)[1].lower() in AUDIO_ONLY
    vids = [infos[s["src"]] for s in segs if infos[s["src"]]["fps"]]
    fps = None if audio_only or not vids else parse_rate(o.fps) if o.fps else vids[0]["fps"]
    size = None
    if fps:
        if o.size:
            try:
                size = tuple(int(x) for x in o.size.lower().replace("*", "x").split("x"))
            except ValueError:
                sys.exit("cut.py: --size 要写成 宽x高，如 1080x1920")
        else:
            size = vids[0]["size"]
        size = (size[0] // 2 * 2, size[1] // 2 * 2)  # yuv420p 要偶数
        for src in srcs:
            if infos[src]["vfr"]:
                print("cut.py: %s 是可变帧率，按 %.3g fps 转成恒定帧率再剪(时长不变)"
                      % (src, infos[src]["fps"][0] / infos[src]["fps"][1]), file=sys.stderr)
            elif not infos[src]["fps"]:
                print("cut.py: %s 没有画面，它那几段是黑场" % src, file=sys.stderr)
    chans = {infos[s["src"]]["channels"] for s in segs if infos[s["src"]]["audio"]}
    chl = (layout(chans.pop()) if len(chans) == 1 else "stereo") if chans else None
    if chl:
        for src in srcs:
            if not infos[src]["audio"]:
                print("cut.py: %s 没有声音，它那几段补静音" % src, file=sys.stderr)
    if not fps and not chl:
        sys.exit("cut.py: 素材里没有能剪的画面或声音")
    if o.dissolve:
        segs = [dict(s, dissolve=s.get("dissolve") or o.dissolve) if i else s for i, s in enumerate(segs)]
    if o.audio_xfade:
        segs = [dict(s, audio_xfade=s.get("audio_xfade") or o.audio_xfade) if i and not s.get("dissolve") else s
                for i, s in enumerate(segs)]
    segs = order_segments(segs, infos, fps)
    wins = audio_windows(segs, infos, fps) if chl else [(0.0, 0.0, 0.0, 0.0)] * len(segs)
    os.makedirs(os.path.dirname(os.path.abspath(o.dst)), exist_ok=True)
    build_segments(o.dst, segs, infos, {"fps": fps, "size": size, "layout": chl, "fit": o.fit, "pad": o.pad},
                   o.fade, o.crf, wins)
    quiet, t = [], 0.0
    overlaps = [s.get("dissolve", 0.0) for s in segs]
    for s, d in zip(segs, overlaps):
        t -= d
        if chl and not infos[s["src"]]["audio"]:
            quiet.append((t, t + s["end"] - s["start"]))
        t += s["end"] - s["start"]
    got, want, report = finish(o.dst, [(s["src"], s["start"], s["end"]) for s in segs], bool(chl), quiet, overlaps, wins)
    nd = sum(1 for d in overlaps if d)
    na = sum(1 for w in wins if w[0] or w[1])
    print("cut.py: %d 段(按给定顺序，来自 %d 条素材%s%s) → %s，%.2fs%s；对照表在 %s.cuts.json" % (
        len(segs), len(srcs), "，%d 处叠化共 %.3fs" % (nd, sum(overlaps)) if nd else "",
        "，%d 处画面硬切、声音过渡" % na if na else "", o.dst, got,
        "，%dx%d %.3g fps" % (size[0], size[1], fps[0] / fps[1]) if fps else "", o.dst))
    if abs(got - want) > 0.1:
        print("cut.py: 注意：成片 %.3fs，按区间应是 %.3fs" % (got, want))
    warn_seams(report)


if __name__ == "__main__":
    main()
