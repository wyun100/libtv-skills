#!/usr/bin/env python3
"""口播脚本字数密度与时间轴校验工具（跨平台 CLI 版）。

默认规范（适用于 15s / 30s 电商带货、图书荐书与短视频口播）：
- 单段语速密度：3.5 ~ 4.5 字/秒（仅统计中文汉字与数字，不计标点与空格）
- 总时长与各段时长之和严格对齐（默认 30s，可通过 --target-seconds 自定义）

示例：
  python check_oral_script.py --demo
  python check_oral_script.py --file segments.json --target-seconds 30 --json
  python check_oral_script.py --text "4:翻开宋画画册，你是不是只看出泛黄？|8:先看这行白话短笺..."
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

DEMO_SEGMENTS = [
    ("钩子", 4.0, "翻开宋画画册，你是不是只看出泛黄？"),
    ("证据一", 8.0, "先看这行白话短笺，它把枝叶纹路拆开讲，旁边还附原画放大图对照。"),
    ("证据二", 8.0, "布脊线装能完全摊平在书案，哑光纸不反光，台灯下翻很久眼睛也松快。"),
    ("收束", 6.0, "不用硬背美术史，睡前十分钟，就能把宋式草木安静带回日常案头。"),
    ("行动", 4.0, "喜欢清雅国风的，点左下角橱窗看目录。"),
]


def count_cjk(text: str) -> int:
    """统计口播正文汉字与数字字数，忽略标点、空白与标记符。"""
    total = 0
    for ch in text:
        if ("\u4e00" <= ch <= "\u9fff") or ch.isdigit():
            total += 1
    return total


def parse_text_spec(spec: str) -> list[tuple[str, float, str]]:
    """解析 '秒数:文案|秒数:文案' 或 '段名:秒数:文案|...' 格式。"""
    segments: list[tuple[str, float, str]] = []
    for idx, chunk in enumerate(spec.split("|"), start=1):
        chunk = chunk.strip()
        if not chunk:
            continue
        parts = chunk.split(":", 2)
        if len(parts) == 2:
            sec_str, body = parts
            name = f"分段{idx}"
        elif len(parts) == 3:
            name, sec_str, body = parts
        else:
            raise ValueError(f"无法解析分段 '{chunk}'，期望 '秒数:文案' 或 '段名:秒数:文案'")
        segments.append((name.strip(), float(sec_str.strip()), body.strip()))
    return segments


def load_segments_from_file(path: Path) -> list[tuple[str, float, str]]:
    """从 JSON 文件加载分段：支持 [{name, seconds, text}, ...] 或 [[name, seconds, text], ...]。"""
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict) and "segments" in data:
        data = data["segments"]
    segments: list[tuple[str, float, str]] = []
    for idx, item in enumerate(data, start=1):
        if isinstance(item, dict):
            name = str(item.get("name") or item.get("stage") or f"分段{idx}")
            seconds = float(item["seconds"])
            text = str(item.get("text", ""))
        elif isinstance(item, (list, tuple)) and len(item) >= 3:
            name, seconds, text = str(item[0]), float(item[1]), str(item[2])
        else:
            raise ValueError(f"JSON 第 {idx} 项格式无效: {item}")
        segments.append((name, seconds, text))
    return segments


def evaluate(
    segments: list[tuple[str, float, str]],
    target_seconds: float,
    min_cps: float,
    max_cps: float,
) -> dict:
    rows = []
    total_chars = 0
    total_seconds = 0.0
    all_seg_ok = True

    for name, seconds, text in segments:
        chars = count_cjk(text)
        density = round(chars / seconds, 2) if seconds > 0 else 0.0
        ok = (seconds > 0) and (min_cps <= density <= max_cps)
        all_seg_ok = all_seg_ok and ok
        total_chars += chars
        total_seconds += seconds
        rows.append(
            {
                "name": name,
                "seconds": seconds,
                "chars": chars,
                "cps": density,
                "ok": ok,
            }
        )

    total_min = int(round(target_seconds * min_cps))
    total_max = int(round(target_seconds * max_cps))
    timeline_ok = abs(total_seconds - target_seconds) < 1e-6
    total_ok = total_min <= total_chars <= total_max
    overall_pass = all_seg_ok and timeline_ok and total_ok

    return {
        "pass": overall_pass,
        "target_seconds": target_seconds,
        "total_seconds": round(total_seconds, 2),
        "timeline_ok": timeline_ok,
        "total_chars": total_chars,
        "recommended_chars_range": [total_min, total_max],
        "total_ok": total_ok,
        "cps_range": [min_cps, max_cps],
        "segments": rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="口播脚本字数密度与时间轴校验工具")
    parser.add_argument("--file", type=Path, help="JSON 分段脚本文件路径")
    parser.add_argument("--text", type=str, help="内联分段文本，如 '钩子:4:台词|卖点:8:台词'")
    parser.add_argument("--demo", action="store_true", help="运行内置 30 秒口播示例校验")
    parser.add_argument("--target-seconds", type=float, default=30.0, help="目标总时长（秒），默认 30")
    parser.add_argument("--min-cps", type=float, default=3.5, help="最小语速（字/秒），默认 3.5")
    parser.add_argument("--max-cps", type=float, default=4.5, help="最大语速（字/秒），默认 4.5")
    parser.add_argument("--json", action="store_true", dest="as_json", help="输出 JSON 格式结果")
    args = parser.parse_args()

    if args.file:
        segments = load_segments_from_file(args.file)
    elif args.text:
        segments = parse_text_spec(args.text)
    elif args.demo:
        segments = DEMO_SEGMENTS
    else:
        parser.print_help()
        return 0

    result = evaluate(segments, args.target_seconds, args.min_cps, args.max_cps)

    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        lo, hi = result["recommended_chars_range"]
        print("== 口播脚本字数密度与时间轴校验 ==")
        print(
            f"阈值：单段 {args.min_cps}-{args.max_cps} 字/秒 | "
            f"总字数 {lo}-{hi} 字 | 目标时长 {args.target_seconds:g}s"
        )
        print("-" * 58)
        for row in result["segments"]:
            status = "PASS" if row["ok"] else "FAIL"
            print(f"{row['name']:<8}\t{row['chars']}字\t{row['seconds']:g}s\t{row['cps']:.2f}字/秒\t{status}")
        print("-" * 58)
        print(
            f"合计：{result['total_chars']} 字 / {result['total_seconds']:g}s | "
            f"时间轴={'PASS' if result['timeline_ok'] else 'FAIL'} | "
            f"总量={'PASS' if result['total_ok'] else 'FAIL'} | "
            f"总判定={'PASS' if result['pass'] else 'FAIL'}"
        )

    return 0 if result["pass"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
