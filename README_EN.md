# LibTV Skills (Community Curated Edition)

<p align="center">
  <strong>16 Cross-Platform Agent Skills & Local CLI Tools Distilled from 88,000+ LibTV Skills for AI Video, Short Drama, E-Commerce Ads, Xiaohongshu Seeding & FFmpeg Editing</strong><br/>
  Unofficial community-curated & refactored edition · Built for <b>Claude Code · Cursor · Codex · Antigravity · OpenCode · OpenClaw</b> — zero proprietary lock-in, 100% locally verifiable.
</p>

<p align="center">
  <a href="./README.md">中文文档 (Chinese)</a> ·
  <a href="#-quick-install">Quick Install</a> ·
  <a href="#-16-curated-skills">16 Skills</a> ·
  <a href="#-local-cli-toolkit">CLI Toolkit</a> ·
  <a href="./examples/short-drama-15s-workflow.md">Short-Drama Demo</a> ·
  <a href="./examples/ecommerce-30s-campaign.md">E-Commerce Demo</a>
</p>

---

## Why This Repo?

- **Lean & Token-Friendly**: 16 curated, non-overlapping skills following the open Agent Skills specification (`skills/<slug>/SKILL.md`, each `<16 KB`) with progressive disclosure into clean `references/*.md` files.
- **100% Platform-Neutral**: Free of closed-platform canvas APIs, dead cloud credentials, or hardcoded paths. Works seamlessly across Seedance 2.5/2.0, Kling 3.0/4.0, Wan 3.0, MiniMax H3, Midjourney V8.2, Flux, and local FFmpeg.
- **16 Verified Local Python CLI Tools**: Oral script pacing checker, K-means palette analyzer, video keyframe extractor, storyboard CSV compiler, character-lock & episode-plan linters, 6D virality scorer, MJ V8.2 linter, and deterministic JSON EDL video editing scripts.
- **CI Quality Gate**: [`scripts/validate_skills.py`](scripts/validate_skills.py) enforces strict YAML schemas, zero broken relative links, zero leakage, and real CLI smoke tests on every commit.

---

## 🚀 Quick Install

```bash
# 1. Install via npx skills (Claude Code, Cursor, Codex, Antigravity, OpenCode)
npx skills add wyun100/libtv-skills

# 2. Or clone manually into your local skills directory
git clone https://github.com/wyun100/libtv-skills.git
cp -r libtv-skills/skills/* ~/.agents/skills/
```

---

## 📦 16 Curated Skills

### 1. E-Commerce, Social Seeding & Paid Ads (5 Skills)
- [`ecommerce-viral-remake`](skills/ecommerce-viral-remake/SKILL.md) — Oral script remake, viral frame-by-frame restore, 30s batch TVC, 20 golden-3s hook presets (`check_oral_script.py`).
- [`qianchuan-ad-factory`](skills/qianchuan-ad-factory/SKILL.md) — 4-part brand brief anatomy, 40+ paid-ad topic arsenal, TikTok UGC, compliance & AB test cards.
- [`ecommerce-visual-studio`](skills/ecommerce-visual-studio/SKILL.md) — Review pain-point mining, high-CTR main images, 375px wireframe → 750px detail page, virtual model, Amazon Listing & A+.
- [`commercial-product-shoot`](skills/commercial-product-shoot/SKILL.md) — Apparel, beauty/jewelry, 3C Apple-style dark studio, automotive, food macro appetite dynamics & luxury TVC.
- [`xiaohongshu-seeding-kit`](skills/xiaohongshu-seeding-kit/SKILL.md) — 15s authentic Xiaohongshu seeding videos, 3:4 cover + carousel layouts, and fisheye handwritten editorial posters.

### 2. AI Short Drama & Comic-Drama Pipeline (5 Skills)
- [`short-drama-script`](skills/short-drama-script/SKILL.md) — Original micro-drama prep, novel adaptation, episode cliffhangers, dialogue capacity gate & cold-read polish.
- [`director-storyboard`](skills/director-storyboard/SKILL.md) — Spatial blocking, 180° axis & eyeline flow, 4 transition contracts, anti-zombie motion (`build_shotlist.py`).
- [`asset-consistency`](skills/asset-consistency/SKILL.md) — M0/M1/M2 asset tiering, character turnarounds & expression grids, scene light motivation & voice anchors.
- [`short-drama-pipeline`](skills/short-drama-pipeline/SKILL.md) — 6-stage industrial production workflow with local quality gates (`check_episode_plan.py`, `check_character_lock.py`, `build_shot_table.py`, `prompt_lint.py`).
- [`action-and-acting-director`](skills/action-and-acting-director/SKILL.md) — Wuxia/action causal chains & L1–L4 impact physics + 6D micro-expression acting physicalization.

### 3. Multi-Model Video & Image Prompt Engines (3 Skills)
- [`seedance-video-prompt`](skills/seedance-video-prompt/SKILL.md) — Dual-route 6-section compiler for Seedance 2.5/2.0, Kling 3.0/4.0, Wan 3.0 & MiniMax H3 (`prompt_builder.py`).
- [`cinematic-image-prompt`](skills/cinematic-image-prompt/SKILL.md) — Anti-plastic optical syntax for MJ V8.2 / Seedream / Flux, director style signatures & virality scoring (`virality_score.py`, `check_mj_prompts.py`).
- [`video-reverse-prompt`](skills/video-reverse-prompt/SKILL.md) — Automated video frame extraction & K-means palette analysis for reverse-engineering prompts (`extract_frames.py`, `extract_palette.py`).

### 4. Local Post-Production, Explainers & Style Packs (3 Skills)
- [`video-post-edit`](skills/video-post-edit/SKILL.md) — Pure local FFmpeg + Python rough cut, silence removal, split-screen, and deterministic JSON EDL rendering (`cut.py`, `edl.py`, `split.py`, `vo_scenes.py`, `frames.py`).
- [`knowledge-explainer-video`](skills/knowledge-explainer-video/SKILL.md) — Document-to-video routing, Vox paper-collage explainers, and SaaS/product launch motion design system.
- [`genre-style-packs`](skills/genre-style-packs/SKILL.md) — Plug-and-play style packs: Oriental aesthetics, Anime/2D PV, Hard Sci-Fi Mecha 3DCG, Suspense/Rules Horror, and MV Beat-Sync / ASMR.

---

## 🛠️ Local CLI Toolkit & Verification

```bash
# Run the full automated validation suite (YAML, links, leakage scan, AST, CLI smoke tests)
python scripts/validate_skills.py
```

---

## Disclaimer & License

This repository is an **unofficial, community-curated and platform-neutral refactored edition** with no affiliation with LibTV. All skills are distilled into clean, cross-platform methodologies without closed-platform APIs, credentials, or third-party raw dumps.

Released under the [MIT License](LICENSE). Contributions, issues, and stars are welcome!
