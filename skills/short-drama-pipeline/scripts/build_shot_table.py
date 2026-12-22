#!/usr/bin/env python3
"""把分镜 JSON 展开成平坦的镜头表（CSV），便于合成阶段逐镜核对。

用法:
    python build_shot_table.py storyboard.json shot_table.csv

输入 storyboard.json 形如:
{"episodes": [{"ep": 1, "shots": [{...}]}]}

输出列: ep, shot, shot_size, camera, duration, visual, characters, speaker, line, ref_images
同时打印时长合计，便于与目标单集时长比对。
"""
import csv
import json
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

COLS = ["ep", "shot", "shot_size", "camera", "duration", "visual", "characters", "speaker", "line", "ref_images"]


def sort_key(shot_id):
    """E01-S007 -> 数字序，避免 S10 排在 S9 前面。"""
    tail = shot_id.rsplit("-", 1)[-1]
    digits = "".join(ch for ch in tail if ch.isdigit())
    return int(digits) if digits else 0


def main(argv):
    if len(argv) > 1 and argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if len(argv) != 3:
        print(__doc__)
        return 1
    with open(argv[1], "r", encoding="utf-8") as f:
        data = json.load(f)
    rows = []
    for ep in data.get("episodes", []):
        shots = sorted(ep.get("shots", []), key=lambda s: sort_key(s.get("shot", "")))
        total = 0.0
        for s in shots:
            total += float(s.get("duration", 0) or 0)
            rows.append({
                "ep": ep.get("ep"),
                "shot": s.get("shot", ""),
                "shot_size": s.get("shot_size", ""),
                "camera": s.get("camera", ""),
                "duration": s.get("duration", ""),
                "visual": s.get("visual", ""),
                "characters": "|".join(s.get("characters", [])),
                "speaker": s.get("speaker", ""),
                "line": s.get("line", ""),
                "ref_images": "|".join(s.get("ref_images", [])),
            })
        print(f"E{ep.get('ep')}: {len(shots)} 镜, 合计 {total:.1f}s")
    with open(argv[2], "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"已写出 {len(rows)} 行 -> {argv[2]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
