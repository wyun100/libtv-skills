#!/usr/bin/env python3
"""Automated quality gate for ai-video-commerce-skills.

Verifies:
1. Exactly 16 standardized ASCII kebab-case skills under skills/.
2. Strict YAML frontmatter (ONLY name & description, folder == name, desc <= 300 chars, SKILL.md <= 16 KB).
3. Zero broken relative Markdown links across ALL .md files in the repo.
4. Zero forbidden platform/path/privacy leakage strings across ALL text files.
5. Zero __pycache__ / *.pyc junk; max relative path <= 140 chars.
6. All .py files parse cleanly with ast.parse, and every CLI script passes --help / functional smoke tests
   under default console encoding (no PYTHONUTF8=1 required).
"""

from __future__ import annotations

import ast
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml
from PIL import Image

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"

EXPECTED_SKILLS = sorted(
    [
        "action-and-acting-director",
        "asset-consistency",
        "cinematic-image-prompt",
        "commercial-product-shoot",
        "director-storyboard",
        "ecommerce-viral-remake",
        "ecommerce-visual-studio",
        "genre-style-packs",
        "knowledge-explainer-video",
        "qianchuan-ad-factory",
        "seedance-video-prompt",
        "short-drama-pipeline",
        "short-drama-script",
        "video-post-edit",
        "video-reverse-prompt",
        "xiaohongshu-seeding-kit",
    ]
)

FORBIDDEN_LITERALS = [
    "E:\\LibTV",
    "E:/LibTV",
    "file:///",
    "C:\\Users\\",
    "f:\\微信",
    "lt_composition",
    "edit_video_v4",
    "edit_composition_project",
    "coze_workload_identity",
    "im.liblib.tv",
    "LIBTV_",
    "write_episodes",
    "ask_human",
    "references/s_grade",
    "references/vertical_ab",
    "references/m2_gems",
    "references/official",
]

REL_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def run_cmd(args: list[str], cwd: Path | None = None) -> tuple[int, str, str]:
    env = os.environ.copy()
    env.pop("PYTHONUTF8", None)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    proc = subprocess.run(
        args,
        cwd=str(cwd or REPO_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        timeout=30,
    )
    return proc.returncode, proc.stdout, proc.stderr


def main() -> int:
    errors: list[str] = []

    # 1. Check 16 skills inventory & ASCII kebab-case slugs
    actual_skills = sorted(p.name for p in SKILLS_DIR.iterdir() if p.is_dir())
    if actual_skills != EXPECTED_SKILLS:
        errors.append(f"Skill inventory mismatch.\n  Expected: {EXPECTED_SKILLS}\n  Actual:   {actual_skills}")
    for slug in actual_skills:
        if not SLUG_RE.match(slug):
            errors.append(f"Invalid slug format (must be ASCII kebab-case): {slug}")

    # 2. Check SKILL.md strict frontmatter & token-friendly size
    for slug in actual_skills:
        skill_md = SKILLS_DIR / slug / "SKILL.md"
        if not skill_md.exists():
            errors.append(f"Missing SKILL.md in skills/{slug}")
            continue
        raw = skill_md.read_text(encoding="utf-8")
        size_bytes = len(raw.encode("utf-8"))
        if size_bytes > 16_384:
            errors.append(f"skills/{slug}/SKILL.md exceeds 16 KB ({size_bytes} B)")
        m = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
        if not m:
            errors.append(f"skills/{slug}/SKILL.md missing valid YAML frontmatter")
            continue
        try:
            fm = yaml.safe_load(m.group(1))
        except Exception as exc:
            errors.append(f"skills/{slug}/SKILL.md YAML parse failed: {exc}")
            continue
        if not isinstance(fm, dict) or set(fm.keys()) != {"name", "description"}:
            errors.append(f"skills/{slug}/SKILL.md frontmatter keys must be exactly {{name, description}}, got {set(fm.keys()) if isinstance(fm, dict) else type(fm)}")
            continue
        if fm["name"] != slug:
            errors.append(f"skills/{slug}/SKILL.md name '{fm['name']}' != folder '{slug}'")
        desc = str(fm["description"] or "").strip()
        if not desc or len(desc) > 300:
            errors.append(f"skills/{slug}/SKILL.md description invalid length ({len(desc)} chars, limit 1..300)")

    # 3. Check forbidden leakage, .pyc, path length, and relative links across repo
    md_files = []
    py_files = []
    total_files = 0
    total_bytes = 0
    for path in sorted(REPO_ROOT.rglob("*")):
        rel = path.relative_to(REPO_ROOT)
        rel_str = rel.as_posix()
        if rel.parts and rel.parts[0] == ".git":
            continue
        if path.is_dir():
            if path.name == "__pycache__":
                errors.append(f"Forbidden __pycache__ directory: {rel_str}")
            continue
        total_files += 1
        total_bytes += path.stat().st_size
        if path.suffix in (".pyc", ".pyo"):
            errors.append(f"Forbidden bytecode file: {rel_str}")
        if len(rel_str) > 140:
            errors.append(f"Relative path exceeds 140 chars ({len(rel_str)}): {rel_str}")

        if path.suffix in (".md", ".py", ".json", ".yml", ".yaml", ".txt", ".csv"):
            txt = path.read_text(encoding="utf-8", errors="replace")
            # Skip checking the validator script itself against its own FORBIDDEN_LITERALS table
            if rel_str != "scripts/validate_skills.py":
                for bad in FORBIDDEN_LITERALS:
                    if bad in txt:
                        errors.append(f"Forbidden string '{bad}' found in {rel_str}")
        if path.suffix == ".md":
            md_files.append(path)
        elif path.suffix == ".py":
            py_files.append(path)

    # Relative markdown links check
    checked_links = 0
    for md in md_files:
        txt = md.read_text(encoding="utf-8", errors="replace")
        # Ignore fenced code blocks when scanning links
        txt_no_code = re.sub(r"```.*?```", "", txt, flags=re.S)
        for target in REL_LINK_RE.findall(txt_no_code):
            target = target.strip()
            if not target or target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            target_path = target.split("#", 1)[0].strip()
            if not target_path:
                continue
            checked_links += 1
            resolved = (md.parent / target_path).resolve()
            if not resolved.exists():
                errors.append(f"Broken relative link in {md.relative_to(REPO_ROOT).as_posix()}: ({target})")

    # 4. AST check on all Python files
    for py in py_files:
        try:
            ast.parse(py.read_text(encoding="utf-8"))
        except SyntaxError as exc:
            errors.append(f"Python syntax error in {py.relative_to(REPO_ROOT).as_posix()}: {exc}")

    # 5. CLI --help checks on all runnable skill scripts (excluding library frames.py)
    cli_scripts = [
        p for p in py_files
        if p.relative_to(REPO_ROOT).parts[0] == "skills" and p.name != "frames.py"
    ]
    for script in cli_scripts:
        rc, out, err = run_cmd([sys.executable, str(script), "--help"])
        if rc != 0:
            errors.append(f"CLI --help failed ({rc}) for {script.relative_to(REPO_ROOT).as_posix()}: {err.strip()[:200]}")

    # 6. Functional smoke tests in an isolated temp directory
    with tempfile.TemporaryDirectory(prefix="skills_smoke_") as td:
        tmp = Path(td)

        # 6a. check_oral_script.py --demo --json
        rc, out, err = run_cmd([
            sys.executable,
            str(SKILLS_DIR / "ecommerce-viral-remake/scripts/check_oral_script.py"),
            "--demo",
            "--json",
        ])
        if rc != 0 or '"pass": true' not in out:
            errors.append(f"Smoke test failed: check_oral_script.py --demo ({rc}) {err}")

        # 6b. prompt_builder.py --no-negative
        rc, out, err = run_cmd([
            sys.executable,
            str(SKILLS_DIR / "seedance-video-prompt/scripts/prompt_builder.py"),
            "--subject", "宋代茶室青瓷茶壶",
            "--micro", "热气轻升、指尖缓缓压住壶盖",
            "--no-negative",
        ])
        if rc != 0 or "青瓷茶壶" not in out:
            errors.append(f"Smoke test failed: prompt_builder.py ({rc}) {err}")

        # 6c. virality_score.py
        rc, out, err = run_cmd([
            sys.executable,
            str(SKILLS_DIR / "cinematic-image-prompt/scripts/virality_score.py"),
            "--hook", "88", "--retention", "84", "--benefit", "86",
            "--dialogue", "82", "--craft", "85", "--compliance", "90",
            "--output-format", "json",
        ])
        if rc != 0 or '"gate": "PASS"' not in out:
            errors.append(f"Smoke test failed: virality_score.py ({rc}) {out[:200]} {err[:200]}")

        # 6d. build_shotlist.py (top-level array with 7-question schema)
        shots_json = tmp / "shots.json"
        shots_json.write_text(
            json.dumps(
                [
                    {
                        "shot_id": "S01",
                        "narrative_function": "建立雨夜对峙",
                        "emotion_goal": "冷峻压抑",
                        "q1_action_now": "剑客按剑伫立破庙门檐下",
                        "q2_just_happened": "暴雨突至马蹄骤停",
                        "q3_who_relationship": "主角独自迎敌",
                        "q4_camera_position": "中景平视",
                        "q5_lens": "50mm 缓慢推进",
                        "q6_lighting": "冷月侧逆光与残烛暖光",
                        "q7_environment": "湿滑青石阶与雨帘",
                        "duration_sec": 5,
                        "aspect_ratio": "9:16",
                        "character_refs": ["CHAR_LIN"],
                        "prompt_en_terms": "50mm lens, slow push-in, 35mm film grain",
                    }
                ],
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        rc, out, err = run_cmd([
            sys.executable,
            str(SKILLS_DIR / "director-storyboard/scripts/build_shotlist.py"),
            str(shots_json),
            "--out-dir",
            str(tmp / "shotlist_out"),
        ])
        if rc != 0 or not (tmp / "shotlist_out").exists():
            errors.append(f"Smoke test failed: build_shotlist.py ({rc}) {err}")

        # 6e. short-drama-pipeline: check_episode_plan, check_character_lock, build_shot_table, prompt_lint
        chars_file = tmp / "characters.json"
        eps_file = tmp / "episodes.json"
        sb_file = tmp / "storyboard.json"
        dummy_ref = tmp / "char_lin.png"
        Image.new("RGB", (64, 64), (40, 80, 120)).save(dummy_ref)

        chars_file.write_text(
            json.dumps(
                {
                    "characters": [
                        {
                            "id": "char_lin",
                            "name": "林渊",
                            "base_image": "char_lin.png",
                            "seed": 42,
                        }
                    ]
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        eps_file.write_text(
            json.dumps(
                [
                    {
                        "ep": 1,
                        "title": "雨夜拔剑",
                        "source": "第1章",
                        "shot_count": 12,
                        "duration": 60,
                        "summary": "雨夜破庙狭路相逢",
                        "hook": "断剑现真容",
                        "characters": ["char_lin"],
                    }
                ],
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )
        sb_file.write_text(
            json.dumps(
                {
                    "episodes": [
                        {
                            "ep": 1,
                            "shots": [
                                {
                                    "shot": "S01",
                                    "duration": 5,
                                    "characters": ["char_lin"],
                                    "ref_images": ["char_lin.png"],
                                    "action": "林渊按剑起身",
                                }
                            ],
                        }
                    ]
                },
                ensure_ascii=False,
            ),
            encoding="utf-8",
        )

        for script_name, extra_args in [
            ("check_episode_plan.py", [str(eps_file), str(chars_file)]),
            ("check_character_lock.py", [str(sb_file), str(chars_file), str(tmp)]),
            ("build_shot_table.py", [str(sb_file), str(tmp / "shot_table.csv")]),
        ]:
            rc, out, err = run_cmd([
                sys.executable,
                str(SKILLS_DIR / "short-drama-pipeline/scripts" / script_name),
                *extra_args,
            ])
            if rc != 0:
                errors.append(f"Smoke test failed: {script_name} ({rc}) {out} {err}")

        # 6f. prompt_lint.py on a valid 6-field DJZS prompt
        lint_md = tmp / "shot_djzs.md"
        lint_md.write_text(
            "subject_definitions:\n"
            "Subject 1 = 林渊，28岁冷峻男性剑客，头戴玄青编织粗麻斗笠，身穿深靛蓝窄袖劲装已被暴雨淋湿紧贴双肩，左颊留有一道三厘米浅旧刀疤，右手反握无穗乌木鞘长剑，腰系磨损皮带。\n"
            "summary:\n"
            "暴雨夜破败古庙木檐下，剑客林渊按剑蓄力，拇指推开剑格震落水珠弹出三寸冷白剑刃，随后轻抬斗笠目光逼视门外暗影，全镜克制推进。\n"
            "retention_analysis:\n"
            "严格保留<Subject 1>的玄青斗笠形制、左颊旧刀疤位置、深靛蓝湿透劲装褶皱以及乌木鞘长剑比例全镜一致；保持破庙木檐左后方冷蓝月光侧光与右前方残烛暖光方向恒定，地面湿滑青石阶反光连续无跳变。\n"
            "detailed_description:\n"
            "[Shot 1] 中景平视，50mm定焦缓慢推进，左后方冷蓝逆光勾勒雨帘，起幅定格在<Subject 1>稳立破庙青石阶左侧三分线、视线朝向右侧门外、双脚踩实地面且嘴唇闭合无对白，右手五指缓缓扣紧腰侧乌木剑柄，雨水顺着斗笠边缘滴落台阶，落幅收束在按剑蓄力的上半身。\n"
            "[Shot 2] At 00:02.200 切入特写斜侧，85mm微距固定机位，右前方暖色侧光打亮铜质剑格，起幅对准湿透衣袖与剑柄，右手拇指向前推开剑格弹出三寸精钢剑刃并震飞一串细密水珠，落幅定格在泛冷光的刃口。\n"
            "[Shot 3] At 00:04.200 回到中近景正面，50mm缓慢推近，冷蓝逆光与门缝暖补光形成高光比，起幅拍<Subject 1>微微抬起斗笠露出左颊旧疤与紧锁眉头，嘴唇闭合无对白，视线死死盯向画右雨幕深处，落幅停在人物眼部。\n"
            "overall_soundscape:\n"
            "密集暴雨持续敲打古庙青瓦与木檐的立体声环境底噪；雨水顺檐角滴落青石阶积水的清脆水花声；第2.2秒铜质剑格弹开与精钢出鞘的清冽金属摩擦声；湿重布料随臂膀微动摩擦的低微衣料声。\n"
            "non_diegetic_music:\n"
            "低沉弦乐长音铺底配合极轻钢琴单音，音量退让在雨声与金属出鞘拟音之下。\n",
            encoding="utf-8",
        )
        rc, out, err = run_cmd([
            sys.executable,
            str(SKILLS_DIR / "short-drama-pipeline/scripts/prompt_lint.py"),
            str(lint_md),
            "--duration", "6",
            "--json",
        ])
        if rc != 0:
            errors.append(f"Smoke test failed: prompt_lint.py ({rc}) {out[:300]} {err[:200]}")

        # 6g. check_mj_prompts.py on 2 valid Song-pastoral MJ V8.2 prompts (--count 2)
        mj_md = tmp / "mj_test.md"
        sample_prompt = (
            "A young adult Chinese woman in a pale celadon Song silk robe kneeling calmly beside a weathered cedar tea "
            "table on a misty riverside wooden pavilion, holding a glazed celadon teapot while pouring warm tea into "
            "two small cups beside bamboo scrolls and fresh lotus leaves. "
            "Clear daylight, warm highlights, green water reflections, photoreal pastoral film still. "
            "--ar 16:9 --v 8.2 --raw"
        )
        mj_md.write_text(f"1. {sample_prompt}\n\n2. {sample_prompt}\n", encoding="utf-8")
        rc, out, err = run_cmd([
            sys.executable,
            str(SKILLS_DIR / "cinematic-image-prompt/scripts/check_mj_prompts.py"),
            str(mj_md),
            "--count", "2",
        ])
        if rc != 0:
            errors.append(f"Smoke test failed: check_mj_prompts.py ({rc}) {out[:300]} {err[:200]}")

        # 6h. extract_palette.py on synthetic multi-color PNG
        pal_png = tmp / "palette_test.png"
        img = Image.new("RGB", (120, 80), (24, 38, 62))
        for x in range(60, 120):
            for y in range(80):
                img.putpixel((x, y), (218, 165, 92))
        for x in range(100, 120):
            for y in range(20):
                img.putpixel((x, y), (210, 48, 48))
        img.save(pal_png)
        rc, out, err = run_cmd([
            sys.executable,
            str(SKILLS_DIR / "video-reverse-prompt/scripts/extract_palette.py"),
            str(pal_png),
            "--k", "4",
            "--json",
        ])
        if rc != 0 or '"palette"' not in out:
            errors.append(f"Smoke test failed: extract_palette.py ({rc}) {out[:200]} {err[:200]}")

    # Print summary
    print("=" * 64)
    print(f"Skills validated : {len(actual_skills)}/16")
    print(f"Markdown files   : {len(md_files)} (links verified: {checked_links})")
    print(f"Python scripts   : {len(py_files)} (CLI --help checked: {len(cli_scripts)})")
    print(f"Repo footprint   : {total_files} files / {total_bytes / 1024 / 1024:.2f} MB")
    print("=" * 64)

    if errors:
        print(f"FAILED ({len(errors)} issues):")
        for idx, e in enumerate(errors, 1):
            print(f"  {idx}. {e}")
        return 1

    print("ALL CHECKS PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
