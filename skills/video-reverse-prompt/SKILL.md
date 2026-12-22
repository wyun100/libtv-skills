---
name: video-reverse-prompt
description: "参考视频抽帧拉片与参考图画风/配色反推提示词技能。通过脚本自动提取视频关键帧与 K-means 主色板/冷暖影调数据，再反推为适配 Seedance、可灵、Wan 3.0、Midjourney 与 Flux 的可复刻结构化提示词。触发词：视频反推、反推提示词、画风拆解、提取色板、扒词、参考视频复刻、复刻画风。"
---

# 视频与画风反推提示词专家（video-reverse-prompt）

本技能用 **“本地脚本量化取证 + 导演级视觉语法反推”** 解决“看到一条爆款视频或神仙参考图，却不知道怎么写成同款提示词”的痛点，输出可直接复刻布光、构图、色彩与运镜的多平台提示词包。

## 1. 双模态反推工作流

| 输入素材 | 本地取证脚本 | 核心输出 |
| --- | --- | --- |
| **参考视频（MP4 / 链接）** | `scripts/extract_frames.py` 自动获取元数据、场景切分、抽取关键帧与拼图 | 逐镜结构表（景别/运镜/时长/转场）+ 适配目标平台的逐镜复刻提示词 |
| **参考图片（1 张或多张）** | `scripts/extract_palette.py` K-means 提取主色 HEX、面积占比、点睛色、高/暗部冷暖与明度对比度 | 量化色彩与影调报告 + 材质/笔触/布光拆解 + 可直接复用的画风生图提示词模板 |

## 2. 本地取证脚本命令

```bash
# 1. 参考视频智能抽帧 + 场景切分 + 关键帧拼图（依赖 ffmpeg + Pillow）
python scripts/extract_frames.py input.mp4 --max-frames 24 --out ./video_analysis
python scripts/extract_frames.py --help

# 2. 参考图 K-means 量化配色、冷暖关系与明度/对比度分析（支持单图或多图风格一致性检查）
python scripts/extract_palette.py ref1.jpg ref2.jpg --k 6
python scripts/extract_palette.py ref1.jpg --k 6 --json
```

多平台语法映射配置见 [assets/platform-presets.json](assets/platform-presets.json)（覆盖主流生图与视频模型语法差异）。

## 3. 反推提示词 6 条精准法则

1. **先读量化数据，再写主观感受**：画风反推必须以 `extract_palette.py` 测出的真实主色占比、暗部比例、对比度与饱和度为底稿，避免肉眼误判“高饱和写成低饱和”。
2. **拆离“风格层”与“题材内容层”**：给用户交付时，把「可复用的画风/光学/色板/运镜骨架」与「原片具体人物/商品/台词」清晰解耦，方便一键替换成用户自己的主体。
3. **不照抄版权元素与水印**：严禁反推保留原片商标、平台水印、真实明星姓名或固定原字幕。
4. **镜头运动写成物理轨迹**：视频反推时必须写出机位怎么动（如“低机位缓推并略微仰拍”），不要笼统写“大片运镜”。
5. **按目标平台做语法转译**：同一套视觉拆解，面向 Midjourney 走精炼英文光学短语 + 参数尾缀，面向 Seedance 2.5 走中文自然叙事六段式，面向 Flux / Seedream 走完整自然语言场景描述。
6. **验证可复现性**：输出最后必须附一份「替换变量说明（把 `[主体]`、`[场景]` 换成什么即可生成同款系列）」。

## 4. 深入参考资料（按需加载）

- 反推决策流程、多平台语法映射与标准输出格式：[references/reverse-workflow-and-syntax.md](references/reverse-workflow-and-syntax.md)
- 画风拆解专业词库（光影、构图、笔触与材质词典）：[references/visual-style-vocabulary.md](references/visual-style-vocabulary.md)
- 反推常见误区与抽帧故障排查：[references/anti-patterns-and-qa.md](references/anti-patterns-and-qa.md)
