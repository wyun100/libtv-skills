#!/usr/bin/env python3
"""把结构化镜头数据（JSON）批量转成"分镜表 CSV + 每节点提示词文本"。

用法：
    python build_shotlist.py shots.json --out-dir ./out

输入 JSON 结构（数组，每个元素一个镜头）：
[
  {
    "shot_id": "S03-C07",
    "narrative_function": "揭示她其实没有走",
    "emotion_goal": "犹豫：观众感到她仍在门口做决定",
    "q1_action_now": "手指在门把上停住、收回",
    "q2_just_happened": "上一镜她已转身要走，手里还攥着钥匙",
    "q3_who_relationship": "她与屋内的人曾亲密、现隔阂，潜台词是想留下但不敢",
    "q4_camera_position": "过肩、平视、中近景、轴线左侧",
    "q5_lens": "50mm，客观不介入",
    "q6_lighting": "侧光、窗光动机、柔光、3200K 暖、低调",
    "q7_environment": "玄关拥挤、夜、暖橙主色、门缝漏光",
    "continuity": "承接转身动作与攥钥匙；交给下镜她背对门",
    "movement": "static，让观众自己看",
    "duration_sec": 3,
    "aspect_ratio": "9:16",
    "character_refs": ["角色卡-女主"],
    "prompt_en_terms": "medium close-up, over-the-shoulder, eye level, 50mm, side light, soft, 3200K warm, low-key, static"
  }
]

输出：
    out/shotlist.csv          分镜表
    out/prompts/<shot_id>.txt 每个镜头的节点提示词
"""

import argparse
import csv
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

CSV_FIELDS = [
    "shot_id",
    "narrative_function",
    "emotion_goal",
    "q1_action_now",
    "q2_just_happened",
    "q3_who_relationship",
    "q4_camera_position",
    "q5_lens",
    "q6_lighting",
    "q7_environment",
    "continuity",
    "movement",
    "duration_sec",
    "aspect_ratio",
    "character_refs",
    "prompt_en_terms",
]

REQUIRED_FIELDS = [
    "shot_id",
    "narrative_function",
    "emotion_goal",
    "q1_action_now",
    "q2_just_happened",
    "q3_who_relationship",
    "q4_camera_position",
    "q5_lens",
    "q6_lighting",
    "q7_environment",
]


def load_shots(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list):
        raise ValueError("输入 JSON 顶层必须是数组")
    return data


def check_shots(shots):
    """七问缺项即视为未完成，直接拒绝生成。"""
    errors = []
    for idx, shot in enumerate(shots):
        sid = shot.get("shot_id", f"#{idx}")
        for field in REQUIRED_FIELDS:
            value = shot.get(field)
            if value is None or (isinstance(value, str) and not value.strip()):
                errors.append(f"{sid}: 缺少必填项 {field}")
    return errors


def build_prompt(shot):
    """中文叙事 + 英文摄影术语。"""
    lines = []
    action = shot.get("q1_action_now", "").strip()
    just = shot.get("q2_just_happened", "").strip()
    env = shot.get("q7_environment", "").strip()
    if action:
        lines.append(action + ("。" if not action.endswith(("。", ".")) else ""))
    if just:
        lines.append("承接：" + just + "。")
    if env:
        lines.append("环境：" + env + "。")
    terms = shot.get("prompt_en_terms", "").strip()
    if terms:
        lines.append(terms + ".")
    ratio = shot.get("aspect_ratio", "").strip()
    dur = shot.get("duration_sec")
    tail = []
    if ratio:
        tail.append(ratio)
    if dur is not None and str(dur).strip() != "":
        tail.append(f"约 {dur} 秒")
    if tail:
        lines.append("，".join(tail) + "。")
    refs = shot.get("character_refs") or []
    if refs:
        lines.append("角色：" + "、".join(refs))
    return "\n".join(lines)


def write_csv(shots, path):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for shot in shots:
            row = {}
            for field in CSV_FIELDS:
                value = shot.get(field, "")
                if isinstance(value, list):
                    value = "、".join(str(v) for v in value)
                row[field] = value
            writer.writerow(row)


def write_prompts(shots, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for shot in shots:
        sid = shot.get("shot_id", "shot").replace("/", "_")
        path = os.path.join(out_dir, f"{sid}.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(build_prompt(shot))
            f.write("\n")


def main():
    parser = argparse.ArgumentParser(description="把镜头 JSON 批量转成分镜表与节点提示词")
    parser.add_argument("input", help="镜头数据 JSON 路径")
    parser.add_argument("--out-dir", default="./out", help="输出目录，默认 ./out")
    args = parser.parse_args()

    shots = load_shots(args.input)
    errors = check_shots(shots)
    if errors:
        print("七问不完整，拒绝生成：", file=sys.stderr)
        for err in errors:
            print("  - " + err, file=sys.stderr)
        return 2

    os.makedirs(args.out_dir, exist_ok=True)
    csv_path = os.path.join(args.out_dir, "shotlist.csv")
    prompts_dir = os.path.join(args.out_dir, "prompts")
    write_csv(shots, csv_path)
    write_prompts(shots, prompts_dir)
    print(f"已生成 {len(shots)} 个镜头：")
    print(f"  分镜表：{csv_path}")
    print(f"  提示词：{prompts_dir}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
