#!/usr/bin/env python3
"""校验镜头表里每个出场角色都有已锁定的形象参考图。

用法:
    python check_character_lock.py storyboard.json characters.json [资产根目录]

检查项:
1. 镜头里引用的角色 id 都在 characters.json 中存在
2. 每个出场角色都有 base_image 且文件存在
3. 每个出场角色都记录了 seed（锁死一致性用）
4. 镜头的 ref_images 里包含该镜所有出场角色的参考图
退出码 0 表示通过，1 表示有问题。
"""
import json
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')


def main(argv):
    if len(argv) > 1 and argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if len(argv) < 3:
        print(__doc__)
        return 1
    root = argv[3] if len(argv) > 3 else "."
    with open(argv[1], "r", encoding="utf-8") as f:
        sb = json.load(f)
    with open(argv[2], "r", encoding="utf-8") as f:
        cs = json.load(f)
    chars = cs.get("characters", cs if isinstance(cs, list) else [])
    by_id = {c["id"]: c for c in chars}
    errors = []
    for cid, c in by_id.items():
        img = c.get("base_image")
        if not img:
            errors.append(f"角色 {cid}: 没有 base_image，先出定妆图")
        elif not os.path.exists(os.path.join(root, img)):
            errors.append(f"角色 {cid}: 参考图不存在 {img}")
        if c.get("seed") in (None, ""):
            errors.append(f"角色 {cid}: 没有记录 seed，形象一致性无法保证")
    for ep in sb.get("episodes", []):
        for s in ep.get("shots", []):
            sid = s.get("shot", "?")
            refs = set(s.get("ref_images", []))
            for cid in s.get("characters", []):
                if cid not in by_id:
                    errors.append(f"{sid}: 出场角色 {cid} 未在 characters.json 中定义")
                    continue
                img = by_id[cid].get("base_image")
                if img and img not in refs:
                    errors.append(f"{sid}: 出场角色 {cid} 的参考图 {img} 未绑定到该镜")
    for e in errors:
        print("[error]", e)
    print(f"角色 {len(by_id)} 个，问题 {len(errors)} 条")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
