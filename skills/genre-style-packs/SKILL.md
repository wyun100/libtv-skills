---
name: genre-style-packs
description: "五大高人气垂直美学与题材风格外挂包：东方美学与历史国风、二次元国漫新海诚 2D PV、硬科幻机甲巨兽 3DCG、悬疑恐怖规则怪谈志怪、以及音乐 MV 歌词卡点与 ASMR 工业声景。可自由叠加至短剧、生图与视频提示词技能。触发词：国风美学、宋式美学、二次元国漫、新海诚风、硬科幻机甲、规则怪谈、悬疑志怪、音乐MV、ASMR声景。"
---

# 热门垂直美学与题材风格外挂包（genre-style-packs）

本技能是一套**可插拔的风格增强外挂库**，专门为 `short-drama-script`、`cinematic-image-prompt` 和 `seedance-video-prompt` 注入高辨识度的垂直赛道视觉语法、物理质感与声景结构。

## 1. 五大风格外挂模块速查

| 风格包 | 适用赛道 | 标志性视觉与声学锚点 |
| --- | --- | --- |
| **Pack 1 · 东方美学与历史国风** | 宋式田园、山海经神话、历史人物传记、古建营造、剪纸/水墨古典动画 | 散点透视与留白、营造法式斗拱结构、绢本/宣纸肌理、清雅天青/黛绿/赭石低饱和色板、古琴竹风环境声 |
| **Pack 2 · 二次元国漫与 2D PV** | 新海诚剧场版光影、赛璐璐手绘番剧、国漫玄幻 3D、水墨无对白战斗 | 丁达尔云层高光、手绘赛璐璐干净线稿与二级赛璐璐阴影、镜头匹配剪辑、高帧率夸张透视动态线 |
| **Pack 3 · 硬科幻机甲与巨兽 3DCG** | 机库机甲启机、深海/废土巨兽、赛博朋克都市、硬核太空科幻 | **去廉价 CG 感铁律**：做旧漆面刮痕/液压油渍/冷凝雾气、真实巨物低机位广角透视、低频金属形变与次声波压迫 |
| **Pack 4 · 悬疑恐怖与规则怪谈** | 中式民俗志怪、规则怪谈、克苏鲁巨神、古装罗生门与现代刑侦 | 四幕错位信息差、可证伪规则条文、阴冷青绿/暗红手电筒窄光束、留白恐惧（不直接全亮展示怪物全貌） |
| **Pack 5 · 音乐 MV 卡点与 ASMR** | 歌词节拍卡点 MV、说唱/舞台编排、解压微距 ASMR 声景短片 | BPM 节拍切镜表、副歌视觉爆发转场、双耳近场微距材质拟音（敲击/摩擦/倾倒/雨声） |

## 2. 叠加使用方式（组合公式）

使用本技能时，明确声明要叠加的 Pack 编号与下游主技能，例如：
- **做宋式美学带货/短片**：`genre-style-packs (Pack 1)` + `cinematic-image-prompt` / `seedance-video-prompt`
- **做玄幻国漫短剧**：`short-drama-script` + `genre-style-packs (Pack 2)` + `action-and-acting-director`
- **做硬科幻机甲大片**：`director-storyboard` + `genre-style-packs (Pack 3)` + `seedance-video-prompt`
- **做中式悬疑规则怪谈**：`short-drama-script` + `genre-style-packs (Pack 4)` + `video-post-edit`
- **做高传播音乐卡点/ASMR**：`genre-style-packs (Pack 5)` + `video-post-edit`

## 3. 跨风格防翻车 4 条原则

1. **巨物感靠参照物与空气透视**：科幻机甲、巨兽与东方天宫巨构必须在前景放置渺小人类/飞鸟/灯塔，并加入大气雾气衰减，否则会像塑料玩具模型。
2. **二次元与写实不混拼**：2D 赛璐璐严禁混入写实皮肤毛孔词；写实 3DCG 严禁混入平涂动漫线稿词，防止模型画风撕裂。
3. **悬疑恐怖靠“光影遮挡 + 声音先行”**：80% 压迫感来自画外异响、忽明忽暗的窄光束与异常违和的小细节，直接贴脸血腥既低级又容易触发审核拦截。
4. **MV 卡点先定 BPM 时间网格**：所有强动作与切镜必须精准落在重拍（Downbeat）上，避免画面漂浮脱拍。

## 4. 深入参考资料（按需加载）

- 东方美学国风与二次元国漫/新海诚风格模板：[references/oriental-and-anime-styles.md](references/oriental-and-anime-styles.md)
- 硬科幻机甲巨兽 3DCG 与悬疑规则怪谈模板：[references/scifi-and-suspense-styles.md](references/scifi-and-suspense-styles.md)
- 音乐 MV 歌词卡点与 ASMR 工业声景指南：[references/mv-beatsync-and-asmr.md](references/mv-beatsync-and-asmr.md)
