#!/usr/bin/env python3
"""解析引擎：元数据 + 场景切片 + 取帧 + 拼图 + 音轨。

用法：
    python3 extract_frames.py "<视频链接或路径>" [--max-frames 24] [--audio] [--out <目录>]

产出（默认写入 ./video_analysis/）：
    metadata.json       画幅比、时长、fps、分辨率
    scene_changes.json  场景变化点（时间戳）
    frames/             关键帧 jpg
    contact_sheet.jpg   带时间戳的拼图总览
    audio.mp3           音轨（--audio 时）
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def ensure_tool(name, install_hint):
    if shutil.which(name) is None:
        print(f"[warn] 未找到 {name}。{install_hint}", file=sys.stderr)
        return False
    return True


def probe(path):
    r = run(["ffprobe", "-v", "quiet", "-print_format", "json",
             "-show_format", "-show_streams", path])
    if r.returncode != 0:
        print("[error] ffprobe 失败，视频可能无法解码。请转 references/troubleshooting.md 的降级路径。", file=sys.stderr)
        return None
    return json.loads(r.stdout)


def scene_changes(path, threshold=0.3):
    # Escape Windows drive colon and backslashes for ffmpeg lavfi movie= filter
    movie_path = path.replace("\\", "/").replace(":", "\\:")
    r = run(["ffprobe", "-v", "error", "-f", "lavfi",
             f"movie={movie_path},select=gt(scene\\,{threshold})",
             "-show_entries", "frame=pkt_pts_time", "-of", "csv=p=0"])
    times = []
    for x in r.stdout.split():
        x = x.strip().strip(",")
        if x:
            try:
                times.append(float(x))
            except ValueError:
                pass
    return times


def extract_frames(path, out_dir, times, max_frames):
    os.makedirs(out_dir, exist_ok=True)
    saved = []
    for i, t in enumerate(times[:max_frames]):
        dst = os.path.join(out_dir, f"frame_{i:03d}_{t:.2f}s.jpg")
        run(["ffmpeg", "-y", "-ss", str(t), "-i", path,
             "-frames:v", "1", "-q:v", "3", dst])
        if os.path.exists(dst):
            saved.append(dst)
    return saved


def contact_sheet(frames, dst):
    if not frames:
        return None
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("[warn] 未安装 Pillow，跳过拼图。pip install pillow", file=sys.stderr)
        return None
    thumbs = []
    for f in frames:
        im = Image.open(f)
        im.thumbnail((320, 180))
        thumbs.append((f, im))
    cols = 4
    rows = (len(thumbs) + cols - 1) // cols
    cw, ch = 320, 200
    sheet = Image.new("RGB", (cols * cw, rows * ch), "black")
    draw = ImageDraw.Draw(sheet)
    for i, (name, im) in enumerate(thumbs):
        x, y = (i % cols) * cw, (i // cols) * ch
        sheet.paste(im, (x, y))
        draw.text((x + 4, y + 182), os.path.basename(name), fill="white")
    sheet.save(dst, quality=85)
    return dst


def extract_audio(path, dst):
    r = run(["ffmpeg", "-y", "-i", path, "-vn", "-acodec", "libmp3lame", "-q:a", "4", dst])
    return dst if r.returncode == 0 and os.path.exists(dst) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source", help="视频链接或本地路径")
    ap.add_argument("--max-frames", type=int, default=24)
    ap.add_argument("--audio", action="store_true")
    ap.add_argument("--out", default="video_analysis")
    args = ap.parse_args()

    ensure_tool("ffmpeg", "请安装 ffmpeg。")
    ensure_tool("ffprobe", "请安装 ffprobe。")

    src = args.source
    os.makedirs(args.out, exist_ok=True)

    # 链接：优先 yt-dlp 下载
    if src.startswith(("http://", "https://")):
        dl = os.path.join(args.out, "source.mp4")
        r = run(["yt-dlp", "-o", dl, src])
        if r.returncode != 0 or not os.path.exists(dl):
            print("[error] yt-dlp 下载失败（可能需登录/反爬）。"
                  "请用户上传视频文件或提供直链；详见 references/troubleshooting.md。", file=sys.stderr)
            sys.exit(2)
        src = dl

    meta = probe(src)
    if meta is None:
        sys.exit(3)

    info = {
        "source": src,
        "duration": float(meta["format"].get("duration", 0)),
        "width": meta["streams"][0].get("width"),
        "height": meta["streams"][0].get("height"),
        "fps": meta["streams"][0].get("r_frame_rate"),
    }
    info["ratio"] = f"{info['width']}:{info['height']}" if info["width"] else None
    with open(os.path.join(args.out, "metadata.json"), "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=2)

    changes = scene_changes(src)
    with open(os.path.join(args.out, "scene_changes.json"), "w", encoding="utf-8") as f:
        json.dump(changes, f, indent=2)

    # 均匀采样 + 场景点合并
    dur = info["duration"] or 0
    uniform = [round(dur * i / max(args.max_frames, 1), 2) for i in range(max(args.max_frames, 1))]
    times = sorted(set(uniform + changes))
    frames = extract_frames(src, os.path.join(args.out, "frames"), times, args.max_frames)
    sheet = contact_sheet(frames, os.path.join(args.out, "contact_sheet.jpg"))

    audio = extract_audio(src, os.path.join(args.out, "audio.mp3")) if args.audio else None

    print(json.dumps({
        "metadata": info,
        "scene_changes": changes,
        "frames": frames,
        "contact_sheet": sheet,
        "audio": audio,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
