---
name: video-post-edit
description: "纯本地 FFmpeg + Python 视频后期剪辑与音画包装技能。覆盖口播去气口粗剪精剪、单行字幕与花字包装、画中画与多格分屏、配音时间轴对齐以及声明式 JSON EDL 确定性剪辑渲染，内置 cut.py / edl.py / split.py / vo_scenes.py / frames.py。触发词：视频剪辑、口播精剪、去气口、字幕花字、画中画、多格分屏、EDL剪辑、FFmpeg剪辑。"
---

# 本地 FFmpeg + Python 后期剪辑与音画包装（video-post-edit）

本技能提供**完全脱离闭源云端画布的纯本地后期剪辑工程方案**：把口播粗剪、时间段拼接、多格分屏、配音卡点与声明式 `edit.json` 剪辑单封装为可确定性复现的本地 Python + FFmpeg 工具链。

## 1. 五大本地剪辑工具速查

全部脚本位于 `scripts/`（依赖本地 `ffmpeg` / `ffprobe` 及 `Pillow` / `numpy`，纯离线运行）：

| 脚本 | 核心用途 | 典型命令 |
| --- | --- | --- |
| `scripts/cut.py` | 按时间段精剪（保留/删除气口、多素材拼接、接缝短淡化防爆音、一次编码出片） | `python scripts/cut.py raw.mp4 out.mp4 --remove "1.2-1.8,5.4-6.0"` |
| `scripts/edl.py` | 声明式 `edit.json` 剪辑单校验与确定性渲染（可随时微调字幕/音量/片段重渲） | `python scripts/edl.py check edit.json` / `python scripts/edl.py render edit.json` |
| `scripts/split.py` | 多格分屏、画中画与动态分隔线对比（自动对齐主体窗口与关键帧动效） | `python scripts/split.py layout.json out.mp4` |
| `scripts/vo_scenes.py` | 配音先行：把逐字转写 JSON 转成精确到帧的场景时间轴与字幕切分点 | `python scripts/vo_scenes.py transcript.json --max-chars 16` |
| `scripts/frames.py` | 多进程并行逐帧分析与处理基础库（供自定义视觉分析或批量帧管线调用） | Python 模块导入 `from frames import ...` |

运行任意 CLI 脚本加上 `--help` 即可查看完整参数与 JSON 协议说明。

## 2. 口播与商业成片包装 6 条硬规范

1. **两段式交付（先粗剪、后包装）**：口播类素材先出“去气口/去废话/连贯无包装粗剪版”确认内容节奏无误，再叠字幕、花字、画中画与 BGM，避免返工重做包装。
2. **声源唯一铁律**：任意时间点只能有 1 条清晰主声轨（口播或原声对白）；叠加 B-roll 画面时默认将 B-roll 原声静音，BGM 响度压低至主声轨下方 `-18dB ~ -24dB`。
3. **单行字幕与安全区规范**：竖屏（9:16）口播字幕单行控制在 **12–16 个汉字内**，避开抖音/小红书底部文案区与右侧点赞按钮区；高亮关键词用语义色花字强调，切忌全屏乱飞遮脸。
4. **非口播画面挂人物画中画**：口播类带货/测评视频切入产品图或录屏 B-roll 超过 3 秒时，可挂固定比例小窗画中画维持“真人讲解陪伴感”与信任度。
5. **接缝防爆音与编码守恒**：硬切音频接缝默认加 `10–15ms` 微淡入淡出（`cut.py --fade 0.012`）；成片统一偶数分辨率（`yuv420p`）与 `+faststart`，确保手机端与各平台秒播无花屏。
6. **声明式剪辑单优先**：复杂多轨包装优先编写结构化 `edit.json` 先跑 `edl.py check` 排查越界与音画错位，通过后再 `render`。

## 3. 深入参考资料（按需加载）

- 口播精剪、单行字幕、花字与画中画包装规格：[references/roughcut-and-packaging.md](references/roughcut-and-packaging.md)
- 声明式 EDL、分屏、抠像与卡点进阶技法：[references/edl-and-ffmpeg-workflow.md](references/edl-and-ffmpeg-workflow.md)
- 音画同步、声源唯一与后期渲染避坑清单：[references/audio-and-pitfalls.md](references/audio-and-pitfalls.md)
