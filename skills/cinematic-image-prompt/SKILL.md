---
name: cinematic-image-prompt
description: "电影级 AI 生图、去塑料感光学语法与导演美学风格词典技能。适配 Midjourney V8.2、Seedream、Flux 与 GPT Image，整合真实摄影胶片肌理、大师四轴风格签名、东方美学布光与六维病毒传播打分，内置 virality_score.py 与 check_mj_prompts.py。触发词：AI生图提示词、Midjourney提示词、去塑料感、电影感生图、导演风格词典、东方美学、病毒打分。"
---

# 电影级 AI 生图与导演美学词典（cinematic-image-prompt）

本技能专为消除 AI 生图常见的“油腻塑料皮肤、过度 HDR、糖水棚拍感”而设计，融合 **真实光学摄影语法（Midjourney V8.2 / Seedream / Flux / GPT Image）+ 电影大师四轴风格词典 + 本地自动化校验与病毒打分工具**。

## 1. 核心工作模式

| 模式 | 适用场景 | 交付产物 |
| --- | --- | --- |
| **模式 A · 电影感去塑料感生图** | 人像写真、剧情关键帧、商业静物、自然光纪实 | 真实摄影光学提示词（机身/焦段/光圈/胶片颗粒/皮肤肌理）+ 对应模型参数 |
| **模式 B · 导演风格四轴注入** | 为剧本/分镜/生图注入特定大师或东方美学气质 | 四轴签名方案（镜头空间 × 影调色温 × 节奏质感 × 情绪色板）+ 可复用风格前缀 |
| **模式 C · 批量 MJ V8.2 提示词质检** | 宋式美学、电影静帧等批量英文 MJ 提示词出图前检查 | 运行 `check_mj_prompts.py` 校验条数、词数区间、画幅与 `--v 8.2` / `--style raw` 规范 |
| **模式 D · 六维病毒传播力门禁打分** | 评估封面/脚本/创意方案上线前的爆款潜力 | 运行 `virality_score.py` 输出加权总分（≥80 PASS / 70–79 WARN / <70 FAIL） |

## 2. 去“AI 塑料感” 6 条光学铁律

1. **用真实器材与介质替代空泛画质词**：禁用 `masterpiece, 8k, ultra realistic, trending on artstation` 等过时堆词；改为具体物理摄影语言（如 `shot on 35mm film, Kodak Portra 400, 50mm f/1.8, subtle film grain, natural skin pores, slight halation`）。
2. **保留“真实不完美”**：写明细微皮肤纹理、自然碎发、衣料微皱、空气尘埃与环境自然暗部，消灭蜡像感与过度磨皮。
3. **单一明确主光动机**：明确光源来源与色温对比（如阴天北窗冷漫射光 vs 3200K 钨丝台灯侧逆光），拒绝四面八方无影平光。
4. **控制动态范围与暗部层次**：允许合理纯黑阴影与自然高光溢出，拒绝把暗部提得发灰的“廉价 HDR 感”。
5. **构图留白与主体比例**：明确前景虚化遮挡、三分法或对称构图以及主体占画幅比例，避免人物机械居中贴脸。
6. **参数与模型严格对齐**：Midjourney 明确 `--ar`、`--v`、`--style raw` 等规范参数；Seedream / Flux / GPT Image 则用自然流畅的中文或英文句式描述，不乱贴 MJ 专属参数尾缀。

## 3. 本地校验与打分工具

```bash
# 1. 六维病毒传播打分门禁（hook 20% + retention 15% + benefit 20% + dialogue 15% + craft 20% + compliance 10%）
python scripts/virality_score.py --hook 88 --retention 82 --benefit 85 --dialogue 80 --craft 86 --compliance 90
python scripts/virality_score.py --json scores.json --output-format json

# 2. 批量 Midjourney V8.2 提示词约束校验（检查条数、词数 50-80、画幅与 raw 模式）
python scripts/check_mj_prompts.py prompts.md --count 10 --aspect 16:9 --version 8.2
python scripts/check_mj_prompts.py --help
```

## 4. 深入参考资料（按需加载）

- 去塑料感光学语法、皮肤肌理与 Midjourney V8.2 参数模板：[references/anti-plastic-and-mj-v8.md](references/anti-plastic-and-mj-v8.md)
- 电影大师四轴风格签名、东方胶片与复古调色词典：[references/director-style-lexicon.md](references/director-style-lexicon.md)
- 布光情绪路由、病毒打分标准与生图避坑清单：[references/lighting-and-pitfalls.md](references/lighting-and-pitfalls.md)
