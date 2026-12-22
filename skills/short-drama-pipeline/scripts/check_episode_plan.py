#!/usr/bin/env python3
"""校验分集计划与角色清单是否闭环。

用法:
    python check_episode_plan.py episodes.json characters.json

检查项:
1. 每集都有集号、覆盖段落、梗概、钩子、预计镜头数
2. 集号连续无重复
3. 预计镜头数与单集时长匹配（平均 3 秒/镜，允许 ±20%）
4. 每集结尾有钩子
5. 梗概里提到的角色 id 都在 characters.json 里存在
退出码 0 表示通过，1 表示有问题。
"""
import json
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

SEC_PER_SHOT = 3.0
TOLERANCE = 0.2
REQUIRED_EP = ["ep", "source", "summary", "hook", "shot_count", "duration"]


def load(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main(argv):
    if len(argv) > 1 and argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if len(argv) != 3:
        print(__doc__)
        return 1
    episodes = load(argv[1])
    characters = load(argv[2])
    char_ids = {c["id"] for c in characters.get("characters", characters if isinstance(characters, list) else [])}
    errors, warnings = [], []
    seen = []
    for ep in episodes:
        num = ep.get("ep")
        for field in REQUIRED_EP:
            if ep.get(field) in (None, "", []):
                errors.append(f"E{num}: 缺少字段 {field}")
        if num in seen:
            errors.append(f"E{num}: 集号重复")
        seen.append(num)
        if not ep.get("hook"):
            errors.append(f"E{num}: 结尾没有钩子")
        count, duration = ep.get("shot_count"), ep.get("duration")
        if isinstance(count, int) and isinstance(duration, (int, float)):
            expected = duration / SEC_PER_SHOT
            if abs(count - expected) / expected > TOLERANCE:
                warnings.append(
                    f"E{num}: {duration}s 对应 {count} 镜，平均 {SEC_PER_SHOT}s/镜应在 {expected*(1-TOLERANCE):.0f}~{expected*(1+TOLERANCE):.0f} 镜之间"
                )
        for cid in ep.get("characters", []):
            if cid not in char_ids:
                errors.append(f"E{num}: 引用了未定义角色 {cid}")
    if seen and sorted(seen) != list(range(1, len(seen) + 1)):
        errors.append(f"集号不连续: {sorted(seen)}")
    for w in warnings:
        print("[warn]", w)
    for e in errors:
        print("[error]", e)
    print(f"共 {len(seen)} 集，{len(errors)} 个错误，{len(warnings)} 个提醒")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
