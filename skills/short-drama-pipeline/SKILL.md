---
name: short-drama-pipeline
description: "短剧与漫剧工业化全流程编排与门禁质检技能。覆盖立项规格、视觉色光圣经、资产母版、分镜台账、草稿验证升正片到音画交付全链路，内置 4 个本地 Python 校验与编译脚本（check_episode_plan.py / check_character_lock.py / build_shot_table.py / prompt_lint.py）。触发词：短剧全流程、漫剧流水线、短剧制片、角色锁表校验、分集检查、提示词体检、DJZS质检。"
---

# 短剧与漫剧工业化全流程（short-drama-pipeline）

本技能提供跨平台、无厂商锁定的短剧/漫剧制片总控流水线，用**显性阶段门禁 + 结构化 JSON 台账 + 4 个本地 Python 自动化质检脚本**保证多集项目不崩设、不断档、不返工。

## 1. 六阶段工业化生产管线与门禁

| 阶段 | 核心产出 | 阶段硬门禁（未过禁入下阶段） | 协同技能 |
| --- | --- | --- | --- |
| **Stage 1 · 立项与分集规格** | `episodes.json`、`characters.json`、视觉色光圣经 | 运行 `check_episode_plan.py` 确认分集字段与出场角色闭环 | `short-drama-script` |
| **Stage 2 · 资产母版锁死** | 角色三视图/场景空镜/道具图库、音色锚点 | M2 核心资产全套就绪，路径写回 `characters.json` | `asset-consistency` |
| **Stage 3 · 导演分镜与锁表** | `storyboard.json`、转场边界与空间站位 | 运行 `check_character_lock.py` + `build_shot_table.py` 零缺失 | `director-storyboard` |
| **Stage 4 · 提示词编译与机检** | 逐镜视频/生图提示词 | 六段式结构化提示词跑 `prompt_lint.py` 达标（≥80 分） | `seedance-video-prompt` |
| **Stage 5 · 草稿验证升正片** | 低成本快模型跑关键动作草稿 → 过检后升主模型精出 | 穿帮/越轴/口型超速镜局部返工，绝不整集盲抽 | `cinematic-image-prompt` |
| **Stage 6 · 剪辑包装与交付** | 精剪成片、音画对齐、字幕与配乐定版 | 音画同步、声源唯一、无黑帧/爆音 | `video-post-edit` |

## 2. 四大本地自动化质检脚本（纯本地运行，零云端依赖）

全部脚本均已适配 Windows / macOS / Linux UTF-8 终端，支持 `--help`：

```bash
# 1. 校验分集计划与角色清单是否闭环（必填字段 + 出场角色均已建档）
python scripts/check_episode_plan.py episodes.json characters.json

# 2. 校验分镜表里每个出场角色都有已锁定的形象参考图
python scripts/check_character_lock.py storyboard.json characters.json ./assets_root

# 3. 将分镜 JSON 展开编译为平坦镜头台账 CSV（含累计时长）
python scripts/build_shot_table.py storyboard.json shot_table.csv

# 4. 六段式结构化视频/图片/道具提示词机检与打分（满分 100）
python scripts/prompt_lint.py shot_01.md --duration 6 --kind video
python scripts/prompt_lint.py shot_01.md --duration 6 --json
```

> **使用边界提示**：`prompt_lint.py` 专为六段式英文键/结构化提示词格式设计（用于自动化门禁体检）；如果你写的是面向 Seedance 2.5 的中文自然叙事稿，请按 `seedance-video-prompt` 的原生规范校验，不要混淆两套格式。

## 3. 制片总控 5 条铁律

1. **对象文件为唯一真相源**：角色设定、分集进度、分镜台账一律落盘为 JSON/Markdown，禁止凭对话记忆续写导致前后吃设定。
2. **先验草稿、后升精模**：单场先用低成本高速度模型跑通构图和动作时序，确认不崩后再切换旗舰模型出终版，节省 60%+ 抽卡成本。
3. **单镜返工，严禁推倒重来**：局部穿帮只改坏镜的动作/光线/尾帧锚点，锁死其余已过检镜头。
4. **时长与节奏先算账**：全集总时长误差控制在目标值 ±5% 内，每镜时长严格匹配目标模型的黄金有效区间（如 5s / 8s / 10s / 15s）。
5. **跨平台解耦**：全部资产与脚本保存在本地项目目录，可自由对接即梦、可灵、Wan、MiniMax、Midjourney 与本地 FFmpeg，不绑定任何单一闭源画布。

## 4. 深入参考资料（按需加载）

- 全链路生产阶段、状态交接与质量门禁协议：[references/pipeline-stages-and-gates.md](references/pipeline-stages-and-gates.md)
- 多模型能力矩阵、选型策略与交付模板：[references/model-matrix-and-templates.md](references/model-matrix-and-templates.md)
- 长链路制片常见故障与排坑指南：[references/production-pitfalls.md](references/production-pitfalls.md)
