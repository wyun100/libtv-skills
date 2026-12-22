#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""宋式田园美学 · 图片提示词文本约束校验。

默认检查：10 条、每条 50–80 词、16:9、V8.2、Raw、A/B 完整光色句、禁止词。
只检查文本约束，不代表模型已生成或审美一定通过。

用法：
    python3 check_mj_prompts.py 草稿.md
    python3 check_mj_prompts.py 草稿.md --aspect 9:16 --version 7 --raw-mode optional --style-profile basic
"""

import argparse
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

# 两条认可原文的完整光色句（不可改写）
LIGHT_A = "Clear daylight, warm highlights, green water reflections, photoreal pastoral film still."
LIGHT_B = "Gentle dappled daylight, natural skin tones, softly receding green foliage. Photoreal pastoral film still."

# 默认禁止词（basic 风格档下始终禁止；用户明确要求对应风格时切换 --style-profile 放开）
FORBIDDEN = [
    "cinematic", "moody", "golden hour", "sunset", "dramatic lighting",
    "fashion editorial", "portrait", "close-up", "low angle",
    "beautiful woman", "village woman", "luminous skin",
    "glowing sleeves", "flowing sleeves", "airy gauze",
    "rustic documentary", "coarse linen", "letterbox",
]

# 与光色句/风格档绑定、不应被单独扩写的词
STYLE_ONLY_WORDS = [
    "cinematic", "moody", "golden hour", "sunset", "dramatic lighting",
    "fashion editorial", "portrait", "close-up", "low angle",
    "beautiful woman", "village woman", "luminous skin",
    "glowing sleeves", "flowing sleeves", "airy gauze",
    "rustic documentary", "coarse linen",
]

PARAM_RE = re.compile(r"--(ar|aspect)\s+(\S+)|--v\s+(\S+)|--raw\b|--sref\b|--style\b|--stylize\b", re.IGNORECASE)


def extract_prompts(text):
    """从 markdown 中提取英文提示词代码块，或退化为按非空行/编号提取。"""
    blocks = re.findall(r"```(?:text)?\s*\n(.*?)```", text, re.DOTALL | re.IGNORECASE)
    prompts = []
    for b in blocks:
        for line in b.strip().splitlines():
            line = line.strip()
            if not line:
                continue
            # 只保留含 MJ 参数或明显英文提示词的行
            if "--" in line or re.search(r"[A-Za-z]{6,}", line):
                prompts.append(line)
    if prompts:
        return prompts
    # 退化：按编号行提取
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"^(?:\d+[\.\)、]|图片\s*\d+|Prompt\s*\d+)[:：\s]+(.+)$", line)
        if m and re.search(r"[A-Za-z]{6,}", m.group(1)):
            prompts.append(m.group(1).strip())
    return prompts


def word_count(prompt):
    """去掉参数后统计英文词数。"""
    body = re.sub(r"--\S+(?:\s+\S+)?", " ", prompt)
    words = re.findall(r"[A-Za-z0-9'’\-]+", body)
    return len(words)


def check_prompt(idx, prompt, args, errors, warnings):
    tag = f"#{idx:02d}"
    wc = word_count(prompt)
    if wc < args.min_words:
        errors.append(f"{tag} 词数 {wc} < {args.min_words}（补一个可见道具或空间关系，不补外貌赞美）")
    if wc > args.max_words:
        errors.append(f"{tag} 词数 {wc} > {args.max_words}（删重复地点和空泛形容词，保留关键字段）")

    # 画幅
    if f"--ar {args.aspect}" not in prompt and f"--aspect {args.aspect}" not in prompt:
        errors.append(f"{tag} 缺少画幅参数 --ar {args.aspect}")

    # 版本
    if not re.search(rf"--v\s+{re.escape(args.version)}\b", prompt):
        errors.append(f"{tag} 缺少或版本不符 --v {args.version}")

    # raw
    if args.raw_mode == "raw":
        if not re.search(r"--raw\b", prompt):
            errors.append(f"{tag} 缺少 --raw")
    # optional: 不强制

    # 光色句：A 或 B 至少完整保留一句
    has_a = LIGHT_A.rstrip(".") in prompt
    has_b = LIGHT_B.rstrip(".") in prompt
    if not (has_a or has_b):
        errors.append(f"{tag} 未完整保留 A 或 B 的光色句（不要为了每条不同而改写）")

    # 额外风格参数
    for bad in ("--sref", "--style", "--stylize"):
        if bad in prompt:
            errors.append(f"{tag} 出现不应添加的参数 {bad}")

    # 禁止词
    if args.style_profile == "basic":
        low = prompt.lower()
        for w in FORBIDDEN:
            if w in low:
                errors.append(f"{tag} 出现禁止词 “{w}”（basic 档禁止；用户明确要求对应风格时才放开）")

    # 人物称呼提示
    if "young adult chinese woman" not in prompt.lower():
        warnings.append(f"{tag} 未使用 young adult Chinese woman 的人物称呼，请确认人数与复数形式")


def main():
    ap = argparse.ArgumentParser(description="宋式田园美学图片提示词文本约束校验")
    ap.add_argument("file", help="含英文提示词的 markdown 草稿")
    ap.add_argument("--count", type=int, default=10, help="期望条数，默认10")
    ap.add_argument("--min-words", type=int, default=50, help="每条最少词数，默认50")
    ap.add_argument("--max-words", type=int, default=80, help="每条最多词数，默认80")
    ap.add_argument("--aspect", default="16:9", help="画幅，默认16:9")
    ap.add_argument("--version", default="8.2", help="MJ 版本，默认8.2")
    ap.add_argument("--raw-mode", choices=["raw", "optional"], default="raw",
                    help="raw 模式：raw=强制 --raw（默认），optional=不强制")
    ap.add_argument("--style-profile", choices=["basic", "open"], default="basic",
                    help="basic=启用禁止词检查（默认），open=用户明确要求对应风格时放开")
    args = ap.parse_args()

    try:
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"无法读取文件：{e}", file=sys.stderr)
        return 2

    prompts = extract_prompts(text)
    errors, warnings = [], []

    if len(prompts) != args.count:
        if len(prompts) < args.count:
            errors.append(f"共提取到 {len(prompts)} 条，少于期望的 {args.count} 条")
        else:
            warnings.append(f"共提取到 {len(prompts)} 条，多于期望的 {args.count} 条")

    for i, p in enumerate(prompts, 1):
        check_prompt(i, p, args, errors, warnings)

    print("== 宋式田园美学图片提示词校验 ==")
    print(f"文件：{args.file}")
    print(f"条数：{len(prompts)}（期望 {args.count}）")
    print(f"约束：{args.min_words}–{args.max_words} 词 / --ar {args.aspect} / --v {args.version} / raw-mode={args.raw_mode} / style-profile={args.style_profile}")
    print("-" * 40)

    if warnings:
        print("\n[提示]")
        for w in warnings:
            print(f"  - {w}")
    if errors:
        print("\n[错误]")
        for e in errors:
            print(f"  - {e}")
        print(f"\n结果：不通过（{len(errors)} 项错误）")
        return 1

    print("\n结果：通过（仅文本约束，不代表模型已生成或审美一定通过）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
