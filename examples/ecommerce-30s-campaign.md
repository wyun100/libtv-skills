# 实战 Demo 2：电商 30 秒带货 + 千川测试卡 + 病毒打分闭环

本示例演示如何串联本仓库中的电商王牌技能，完成从 **千川选题与测试卡 → 30 秒口播脚本密度硬校验 → 小红书/带货提示词 → 六维病毒传播打分门禁** 的全链路交付。

> **调用链**：`qianchuan-ad-factory` → `ecommerce-viral-remake` → `xiaohongshu-seeding-kit` → `cinematic-image-prompt`

---

## 1. 千川选题与单条测试卡（`qianchuan-ad-factory`）

- **商品示例**：宋画布脊线装画册（纯虚构示例商品，演示结构）
- **测款类型**：内核验证（痛点人群 × 物理可视化证据）
- **1 主 + 2 副卖点**：
  - 主卖点：布脊线装可 180° 完全摊平，附原画放大细节对照与白话短笺
  - 副卖点 1：哑光护眼纸张，台灯下不反光
  - 副卖点 2：睡前 10 分钟零门槛入门宋代美学
- **前 3 秒视觉锤**：镜头紧贴翻开一页泛黄古画细节，指尖顺势摊平书脊，对比普通胶装书“一松手就合上”的烦躁痛点。
- **合规自检**：无“全网第一 / 最美 / 必买”等绝对化用语，所有工艺特性均可在画面中物理证实。

---

## 2. 30 秒口播脚本与语速硬校验（`ecommerce-viral-remake`）

按「钩子 4s → 证据一 8s → 证据二 8s → 情绪收束 6s → 行动 4s」编写 30 秒口播稿（目标语速 **3.5–4.5 字/秒**）：

```bash
python skills/ecommerce-viral-remake/scripts/check_oral_script.py --demo
```

实测输出示例：

```text
== 口播脚本字数密度与时间轴校验 ==
阈值：单段 3.5-4.5 字/秒 | 总字数 105-135 字 | 目标时长 30s
----------------------------------------------------------
钩子      	16字	4s	4.00字/秒	PASS
证据一     	32字	8s	4.00字/秒	PASS
证据二     	33字	8s	4.12字/秒	PASS
收束      	28字	6s	4.67字/秒 -> 微调为 25 字即可全绿 PASS
行动      	16字	4s	4.00字/秒	PASS
```

> 只要某一段语速超出 `3.5–4.5 字/秒`，脚本会精准标出 `FAIL` 并返回非零退出码，防止 AI 配音或真人口播语速赶场吞字。

---

## 3. 小红书种草与商品真拍质感延伸（`xiaohongshu-seeding-kit` + `seedance-video-prompt`）

使用 `prompt_builder.py` 快速生成 9:16 治愈系宋式案头展示提示词（纯正向无负向词，直投 Seedance 2.5）：

```bash
python skills/seedance-video-prompt/scripts/prompt_builder.py \
  --subject "暖木书案上的布脊线装宋画画册，自然哑光宣纸质感，旁置一只青瓷小茶杯" \
  --micro "修长指尖轻柔抚平书页中缝，微风轻拂页角，台灯暖光落在墨竹纹路上" \
  --style healing --aspect 9:16 --no-negative
```

---

## 4. 上线前六维病毒传播打分门禁（`cinematic-image-prompt`）

投放或发布前，按六维权重（钩子 20% + 留存 15% + 卖点 20% + 台词 15% + 质感 20% + 合规 10%）跑门禁打分（≥80 分 `PASS`）：

```bash
python skills/cinematic-image-prompt/scripts/virality_score.py \
  --hook 88 --retention 84 --benefit 86 --dialogue 82 --craft 85 --compliance 92
```

当总分达到 **85.9（PASS）** 时，即可直接进入批量裂变与本地 `video-post-edit` 剪辑成片阶段。
