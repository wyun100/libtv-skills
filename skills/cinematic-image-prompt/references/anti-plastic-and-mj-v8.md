# 去塑料感摄影语法与 Midjourney V8.2 / Seedream / Flux 参数模板


---

## MJ V8.2 与多模型参数模板库

### AI 生图核心模板与 Midjourney V8.2 参数专册

> 隶属 `06_AI生图与电影美学去塑料感_终极融合版`（v2.1-adapted 无损拆分专册）。主入口见 ``../../SKILL.md``。

## ④ 可直接复制套用的核心模板与表格

### 4.1 MJ 官网一段式电影感五段论模板（图案 A · 单张默认）

> **顺序死守**：① 类型声明 → ② 构图机位六件套 → ③ 主体与环境（含 Moment） → ④ 光与材质四拍（**光 → `#HEX` 色板锁 → 实拍锚 → DP≤2**） → ⑤ 负向四拳 + 官方参数尾。写成**一段连续长文**，不分点！

**中文版模板（≤900 字符）**：
```text
一张真实电影摄影质感的[类型/题材]场景，[21:9超宽银幕 / 16:9宽银幕 / 3:4竖版]构图。机位位于[具体高度与物理角度，如行人高度侧后方45度/航拍微俯60度]，[24mm超广角/35mm/85mm变形宽银幕]光学，采用[三分法/单点透视/框中框/对角线]构图，前景[具体实体遮挡物如湿润栏杆/雨滴玻璃/薄雾枝叶]，刻意保留[30%-50%]的[天空/暗部/水面]负空间，焦点落在[视觉落点元素]。画面中[数量控制：如仅有一名成年人]，[主体外貌/服装简洁锚点]，[Moment「刚刚」动作瞬间]，主体占比保持克制不撑满画面；环境逐物写实：[物体1材质]、[物体2材质]、[路面/墙面真实使用痕迹]，画面内无任何可读文字。光线由画内[具名实用光源：窗外阴天漫射/低角度斜阳/烛台/油灯]从[方位+高度角]射入，光质[硬/柔]，色板锁死：[主色名] #HEX 占[40-60]%，[辅色名] #HEX 占[20-30]%，[点缀色名] #HEX 占[≤5]%只做高光反射，其余[X]%交给环境实用光；[明暗收束句：高调/低调二选一，见4.4]。ARRI Alexa Mini LF 实拍质感，[35mm/变形宽银幕]镜头，Kodak胶片色彩科学，克制天然颗粒，真实片场服化道与物理阴影，摄影氛围参考[DP名≤1句]。完全不要CG感、3D渲染、游戏截图、插画、动漫、塑料材质、[时代穿帮物]、文字、字母、Logo、水印、[2-4个本场景死亡点]。 --ar 21:9 --v 8.2 --style raw --s 100
```

**纯英文直贴版模板（≤1900 字符 · 零中文 · 单段直接复制）**：
```text
Photoreal live-action [genre/scene] film still, [21:9 wide / 16:9 / 3:4 vertical] frame. Camera at [exact physical height and angle], [24mm wide / 35mm / 85mm anamorphic] lens, [composition rule], foreground [specific physical occlusion], [30-50]% deliberate negative space in [sky/shadow/water], focal point on [visual anchor]. [Single/distinct numbered subjects with minimal stable traits], caught just as [Story Moment action — "having just paused..."], restrained subject scale; grounded environment featuring [object 1 material], [object 2 material], natural wear and contact shadows, no readable text anywhere in frame. Motivated light from [named practical source] entering from [direction and height], [hard/soft] quality. Palette locked: [base] #HEX [X]% as base, [support] #HEX [Y]%, [accent] #HEX [Z]% on highlights only, remaining [R]% given to practical spill from [source]. [Low-key: shadows kept open and layered rather than crushed to black / High-key: open airy highlights, clean layered shadows]. Shot on ARRI Alexa Mini LF, subtle natural film grain, practical set realism, real costumes, soft highlight roll-off, cinematography reminiscent of [1 DP reference]. --ar 21:9 --v 8.2 --style raw --s 100 --no CGI, 3D render, game screenshot, illustration, anime, plastic texture, [anachronisms], text, letters, logo, watermark, [2-4 scene fail-points]
```

> **空镜/无人场景改写**：删去人物描述，必补**尺度句**（「尺度只由建筑体量与地面收束线条/正常大小木舟给出」）和**清场句**（「画面空无一人，无道具散落」）。

---

### 4.2 图案 B：成套场景集锁（≥6 张同题材一致性专用）

第一句用**构图锁**替代类型声明，整套 6–25 张**逐字复用首句锁与尾段锚**，只替换「中段主体环境 + 单组色板变量」：
- **锁 A（对称仪式）**：`16:9宽银幕构图，严格单点透视：机位贴近中轴线人眼高度平视向前，左右建筑与列柱严格对称，灭点落于画面正中偏下……`
- **锁 B（偏置纵深）**：`16:9宽银幕构图，三分法偏置：主体沿右侧 1/3 竖线落位，左侧留出 40% 负空间与引导线延伸至深处……`
- **锁 C（史诗大景别）**：`21:9超宽银幕构图，极高空微俯大远景，主体压缩至下三分之一处，天空/雾层占画面 55% 以上……`
- **一致性秘诀**：第 1 张满意后，全套挂载同一张图 `--sref <满意图URL> --sw 100`，比纯文字重写稳 5 倍。

---

### 4.3 GPT 稳固四层 + 去塑料感纯净 Recipes（GPT Image / Seedream / 通用）

**稳固四层执行顺序**：`① Shot & Composition（骨架/光学/前景/留白） → ② Mood & Grade（光向/光质/时段/Key Level/2–3色板/≤1氛围词） → ③ Material-Light（按需挂材质模块，物理响应） → ④ Clean Anti-Artifact + 精简 Avoid`。

**直接复制型 Recipes（已内置去油去塑料词，按题材取用）**：

- **通用干净基底（挂尾）**：
  `physically distinct material classes, protected highlight texture, smooth cinematic highlight rolloff, readable shadow-side structure, localized contact shadows, distance- and roughness-correct reflections, motivated grazing light, restrained atmosphere, clean rendering, balanced detail, realistic detail only, natural texture only, clean gradients, minimal repetitive patterns.`
- **超写实人像 / 生命感人像**：
  `[subject & action], natural facial planes, clean eye highlights, matte skin with soft specular highlights (never greasy), subtle pore texture and peach fuzz only where visible, hair grouped into readable strands, fabric weave only on close cloth, soft diffused key light with gentle bounce, clean blurred background.` + 窄避坑：`Avoid: waxy skin, glossy TV-drama skin, dirty pore noise, ghost texture, latent artifacts, noisy bokeh, watermark-like marks, uniform plastic gloss.`
- **暗场 / 夜景低照度**：
  `Smooth dark tones with readable shadow floor, clean value separation around silhouette, low texture background, controlled rim light only on edges, localized contact shadows, subtle reflections only on intended wet surfaces.` + `Avoid: muddy shadows, crushed blacks, noisy bokeh, over-sharpened grime, dirty AO halos.`
- **同色系 / 单色高级感**（防融成一坨塑料）：
  `Every major surface remains distinct through physical response: [A] is [matte/value], [B] is [satin/roughness], [C] is [absorbing/weave]. Separate them with grazing light, highlight width, and contact shadows rather than new colours or outlines.`
- **脏图/塑料废图清盘重写**（不要说「去掉这张图的脏东西」，要**重建干净概念**！）：
  `Regenerate the same concept as a clean-slate image: [lock subject, pose, composition, style, palette]. Rebuild the rendering with physically distinct material classes, clean material separation, protected highlight texture, smooth highlight rolloff, localized contact shadows, balanced detail, controlled highlights, clean gradients, and minimal repetitive patterns.`

---

### 4.4 锁色公式与明暗收束句双版（防「整体明亮」毁掉夜戏）

| 档位 | 适用 | 句式公式（占比合计必为 100%） |
| :--- | :--- | :--- |
| **六色全锁** | 无人空镜、成套场景集 | `色板只用六色：A #HEX 占X%，B #HEX 占Y%，…（共6色合计100%）。` |
| **四色锁** | 有人物、道具、复杂叙事 | `色板锁死：主色 #HEX 占40–60%打底，辅色 #HEX 占20–30%，点缀色 #HEX 占≤5%只做高光，其余 X% 交给环境实用光（具体光源）。` |

- **高调收束句（日景/雪景/沙漠/`mean_luma > 0.55`）**：`亮部由 X 与 Y 主导，暗部只用 Z 压边、保持通透有层次不糊死黑；整体明亮、空气通透、不灰不闷。`
- **低调收束句（夜戏/室内/烛光/剪影/`mean_luma < 0.35`）**：`暗部由 Z 与 W 压住画面六成，亮部只留一处窄小暖色高光，暗部仍保持通透层次不糊死黑；整体低照度、暗而不脏。`

---

### 4.5 Midjourney 官网 V8.2 参数矩阵 & 原生锁定参数

> **口径同步**：《通用媒体规格（2026-12-19）》收录可用图像模型含 `Midjourney V8.2 / V8.1 / V7 / Niji7`、`生图模型 2.5/2.6 (Pro/Fast)`、`Seedream 5.5 / 5.0 Pro`、`MiniMax H3 Image / Highspeed`、`Kling Image 4.0`、`General image Pro / V2`。**Official V8.0 已停用，统一用 `--v 8.2`**（回退老版本用 `--v 8.1`）；**严禁使用镜像站无效参数（`--hd` / `--preview`）及 V8.2 不用的 `--q`、`--cref`、`::` 多重权重**。

| 用途 / 需求 | 推荐画幅 | 官方标准参数行 | 作用说明 |
| :--- | :---: | :--- | :--- |
| 单张电影叙事/空镜 | `21:9` | `--ar 21:9 --v 8.2 --style raw --s 100 --no ...` | `--raw / --style raw` 默认必挂，防自动往糖水海报漂 |
| 成套场景集 | `16:9` | `--ar 16:9 --v 8.2 --style raw --s 100 --no ...` | 兼顾多机位信息量与视频画幅 |
| 海报/人像/封面 | `3:4` / `9:16` | `--ar 3:4 --v 8.2 --style raw --s 100` | 竖构图优先 |
| VFX 高可控底板 | 按需 | `--v 8.2 --style raw --s 35 --chaos 0` | 压低随机变异 |
| **锁色板/影调** | — | `--sref <色卡图URL> --sw 100`（弱化 `50–70`） | 一条只挂一张色卡，不抢构图 |
| **锁主体/角色** | — | `--oref <参考图URL> --ow 100` | 主体一致；漂移严重转 GPT 稳固 |
| 固定复现 / 低清试构图 | — | `--seed <数字>` / `--draft`（支持时） | 选定底图后锁 seed 单变量微调 |
| 显式授权人物风格化 | — | `--p <用户专属P值代码>` | **仅用户明确要求时追加，绝不默认偷挂** |

*(注：若图片仅在本地聊天无公网 URL，严禁编造伪 URL 或把本地路径写入 `--sref`，改为输出文字版并提示用户在网页端手动上传至 Style Reference 区。)*

---

### 4.6 八张情绪配方卡 × 色系交叉防撕裂表 × 十大 DP 匹配

| 情绪卡（氛围词≤1） | 构图 / 机位 / 景别 | 光 / 时辰 / 色调 | 首选色系 | 🚫 禁配色系 | 匹配 DP 参考（调味≤1句） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **epic 史诗** | EWS 超远景+低角度+留白 50%+ | 黄金/冷单色、变形宽银幕 | 动作史诗/大地暖调 | 浪漫柔光 | Greig Fraser（沙丘巨构）/ Hoytema |
| **solitary 孤独** | WS 全景+负空间+剪影/背影 | 降饱和、静态 | 极简冷构/东方留白 | 高饱和热闹 | Roger Deakins（雾/暗部）/ 侯孝贤 |
| **danger 危险** | 紧框架、低调 | 单硬侧光源、深阴影、冷调 | 冷调惊悚/霓虹黑色 | 暖调柔光 | Gordon Willis（低调琥珀顶光） |
| **unease 不安** | 荷兰角+压迫框 | 高对比 | 超现实畸变/冷调 | 暖调柔光 | David Lynch 调性 / Storaro |
| **poetic 诗意** | MS/WS+侧角度 | 柔光、邻近色、胶片颗粒 | 大地暖调/复古柔光/留白 | 高饱和/霓虹 | Emmanuel Lubezki / 赵婷 |
| **sacred 神圣** | 严格对称 | 顶光+体积光柱 | 极简冷构/巴洛克 | 赛博霓虹 | 张艺谋（对称色块）/ 库布里克 |
| **gritty 粗粝** | 手持呼吸感 | 阴天自然光、降饱和、16mm 颗粒 | 冷调/阴天自然 | 柔光/巴洛克 | Janusz Kamiński |
| **intimate 亲密** | 近景+浅景深 | 柔光+局部暖点缀 | 复古柔光/暖调 | 高饱和 | Christopher Doyle（霓虹手持诗） |

*(其余常用 DP：完美对称粉彩 → Wes Anderson / Robert Yeoman；沙漠雾景 → Roger Deakins `Sicario` / `BR2049`。记住：**设备/胶片锚为主料，DP 名仅为末句调味**。)*

---

### 4.7 两大高人气专项骨架（速取）

- **中式诗意巨物美学（MJV8）**：以真实摄影呈现「可居可游的东方超现实尺度」（如巨荷/银杏/古建天幕）。核心五要素：① **真实尺度证据**（用正常大小成年人 `normal-sized adult woman dwarfed by...`、木舟、瓦房对比，禁写 `tiny woman`）；② **生活关系**（撑舟/喝茶/垂钓，有身体落点）；③ **清新色系**（青绿/灰绿/墨绿打底 + 天青/水蓝拓空 + 米白/藕粉点缀）；④ **自然透光与蜡质/织纹真实**（叶脉厚薄、侧逆光透薄纱与花瓣，深绿阴影有层次不刷白雾）；⑤ **70–120 英文词紧凑收尾**：`--ar 16:9 --v 8.2 --raw --s 100 --no text, watermark, logo, anime, cartoon`。出图后接 **4s 中文动态提示词**（单运镜+单动作+风/水波联动）。
- **NPR 手绘动画静帧（如《双城之战》）**：核心由 8 项关系共同成立——**① 块面化三维角色体积 + 柔和渐变 + 局部手绘叠色**（禁木雕全脸硬切或满图碎笔触）；**② 横向层叠前景遮挡**；**③ 动机暖光打脸手 + 冷环境勾边**；**④ 深青绿/蓝黑托暖琥珀肤色/黄铜金**；**⑤ 材质反光分级**（金属窄硬高光/皮革低反光/布料吸光/皮肤叠色柔亮/眼球一点精亮）；**⑥ 装饰面 × 功能粗构件对照**；**⑦ 烟雾介质散射光**；**⑧ 16:9 中文纯自然语言直出 GPT**（禁 `--ar` 与真人毛孔摄影词）。

---


---

## 真人质感、皮肤肌理与场景光影配方

### A/B/C 级高价值遗珠精华专册（Scene Prompt / 东方配色 / 肤质与 CCD 抓拍）

> 隶属 `06_AI生图与电影美学去塑料感_终极融合版`（v2.1-adapted 无损拆分专册）。主入口见 ``../../SKILL.md``。

## 八、A/B/C 级高价值遗珠精华融合补充

> **本轮定位（v1.1-fused 增量）**：在不改动 ①~⑦ 既有体系的前提下，萃取 **7 项独创性极高的 A/B 级生图与美学遗珠**，补齐「**中性灰 5 阶 Value Map 与单一色彩基准全英语骨架 → 8 档东方配色气候与材质光学双写 → 「视觉命题」与 6 维候选筛选 → 五级证据继承防样本污染 → 四条肤质路线/中画幅画质锁/15 次止损 → CCD 生活感抓拍四步法与 5 大实测失效模式 → GPT Image 2.5 蒙版编辑与规格规范**」。**全章严格对齐 §4.5：Midjourney 统一使用 `--v 8.2 --style raw --s 100` 与 `--oref URL --ow 100`（剔除原遗珠中停用的 `--v 6.1 / --cref / --q` 等旧参数）。**

### 8.1 本轮新增遗珠来源清单（7 项）

| 遗珠名称 | 等级/分数 | 独有增量贡献 | 衔接与口径备注 |
| :--- | :---: | :--- | :--- |
| **Scene Prompt** | B64 | `Value map:` 中性灰 5 阶、单一色彩基准源+完整调色参数块、5 大电影机单选矩阵、12 段英文 `PROMPT…Avoid:` 骨架与改稿锁 | 补强 §4.1/§4.3 宏大场景与环境概念图英语直出 |
| **MJ V8.2 场景图提示词** | A78 | 8 档东方配色气候表（含 4+2 混合规律）、美感发动机轮换、五道场景门禁与材质物理+光学双写铁律 | 剔除原文过时 `--q/--cref`，对齐 `--v 8.2 / --oref` |
| **Midjourney v8.2 Prompt Skill** | A75 | 「视觉命题」创意前置层（意境主导 vs 核心装置主导）、6 维候选评分与批量 2× 筛选审计 | 补强 §③ Step 0 Creative Meeting |
| **Midjourney Prompt 3.0** | A77 | 五级证据继承分类、防单一成功样本污染、「用户说喜欢≠挑刺改图」、洗图三段思路（GPT→MJ→放大） | 补强 §③ Step 5 与多轮迭代纪律 |
| **奥斯卡电影感文生图提示词** | A78 | 四条肤质路线表、单图 1–2 强条件约束预算、真实拍摄损失 7 选 1–3、`QUALITY LOCK-T2I` 与 15 次迭代止损 | 剔除原文过时 `--v 6.1/--cref`，对齐 `--v 8.2` |
| **真实感写真生成器** | A75 | 主风格+子分支+可叠加器材（默认 CCD）三层架构、抓拍四步法技巧库（兼道具遮手防多指）与 5 大实测失效模式 | 扩展 §5.5 生命感人像真实感抓拍支线 |
| **GPT Image 2.5 生图云** | B47 | `gpt-image-2.5-sunburst` 通用规格（16 倍数宽高/透明 PNG/蒙版重绘/最多 16 图合成）与稳定性控制 | 去私有凭据绑定，仅留通用参数与工程规矩 |

---

### 8.2 Scene Prompt：中性灰 `Value map:`、五款电影机矩阵与全英语 12 段骨架（B64）

- **前置门禁**：先定 `室内 / 室外`（室外再定 `人视图 / 半鸟瞰 / 鸟瞰`）；有参考图时明确 **`原创改写`**（借光色材质氛围，禁抄布局主体）或 **`1:1 复刻`**。
- **改稿锁（Revision Lock）**：已交付的 Prompt 视为锁定基线——返修**只改用户点名维度，完整重发全文（禁发 diff）**；删除某个物体时只删该词，**禁止自行回填或重排构图**。
- **`Value map:` 中性灰 5 阶铁律**（紧跟 `Lighting:` 后，**严禁混入彩色色块**）：
  `V1 #121212, near-black: deepest foreground shadow; V2 #3D3D3D, dark: structural shadow mass; V3 #777777, middle gray: dominant environment; V4 #BDBDBD, light: lit planes; V5 #F0F0F0, near-white: restrained focal highlight.`
- **单选电影机矩阵（一条 Prompt 只准挂一台机身）**：
  - `ARRI ALEXA 65`：史诗地貌、宏伟建筑、沙漠地平线；
  - `ARRI ALEXA Mini LF`：真实叙事片场、室内外人性化写实；
  - `RED V-RAPTOR XL 8K`：高 VFX 动作、载具、巨兽破坏、大裁切重构；
  - `ARRI 35` / `Panavision 35mm film camera`：时代/纪实颗粒触感；
  - `IMAX 15/70 film camera`：极少数超宏大奇观。
- **无参考图时的「单一色彩基准源」规则**：禁列两部以上电影！`Cinematic color tone:` 只准写 **1 个带引号出处**（如 `"Dune: Part One", directed by Denis Villeneuve` / `"Shogun"` / `"Black Myth: Wukong"` / `"The Last of Us"` / `"Harry Potter and the Prisoner of Azkaban"`），紧跟 `Photography / grading parameters:` 写全色彩空间、LUT、白平衡 K 值、曝光、反差曲线、高光滚降、焦段光圈、ISO（日 100–400 / 火光夜景 1600）、`180°` 快门与柔光镜策略。

```text
PROMPT: [英文总览：风格锚点+空间视角+单一电影机+焦段构图+视觉层级]
Foreground: [前景遮挡、尺度锚与材质]
Middle ground: [核心主体、动线与关系]
Background: [远景地理、建筑、天气空气纵深]
Lighting: [时刻、主光、环境光、薄雾、反差、曝光]
Value map: [V1 #121212 ~ V5 #F0F0F0 中性灰明度分配]
Color palette: [仅用户提供参考图时使用；否则替换为下方两项]
Cinematic color tone: [仅纯文生使用：单一引用片源与光色行为]
Photography / grading parameters: [仅纯文生使用：完整相机与调色参数块]
PHOTOGRAPHIC TONE: [物理真实、材质、镜头响应、高光滚降]
Positive supplement: clean high-definition cinematic image, physically plausible materials, crisp clean edges, readable spatial depth, controlled exposure, refined background detail.
Negative supplement: grainy texture, digital noise, stains, dirty textures, chromatic speckles, compression artifacts, pixelation, oversharpening, fragmented artifacts.
Avoid: [针对性排除项，末尾收束]
```

*(注：条件段 `Color palette:` 与 `Cinematic color tone: + Photography / grading parameters:` 二选一，严禁留空段。)*

---

### 8.3 MJ V8.2 场景图：8 档东方配色气候、美感发动机与双写铁律（A78）

#### (1) 8 档东方配色气候速选表（混色时默认 6 组 = 4 主 + 2 辅，整组 ≤3 套）

| # | 气候名 | 直接可用配色短语 |
| :-: | :--- | :--- |
| 1 | **暖金云宫**（默认） | 暖金色、象牙白、朱红色与青蓝色的电影配色 |
| 2 | **高空清寒** | 雪白色、冰蓝色、冷金色与淡墨青的高空清寒配色 |
| 3 | **夕照云海** | 夕照蜜金、云霞粉、深朱红与淡紫灰的柔和电影配色 |
| 4 | **雨后青玉** | 雨后瓷白、浅青绿、湿润石灰与淡金色的通透配色 |
| 5 | **月白神域** | 银白色、月光蓝、雾灰色与暗金色的冷月电影配色 |
| 6 | **松影园林** | 玉白色、孔雀青、浅金色与松影墨绿的东方园林配色 |
| 7 | **殿内仪式** | 古铜色、暖琥珀、深木色、象牙白与云雾蓝的殿内仪式配色 |
| 8 | **赤金神宫** | 深朱红、鎏金色、烟灰蓝与象牙白的赤金神宫配色 |

#### (2) 美感发动机轮换、材质双写与五道门禁
- **去同质化轮换**：每张写明「主要靠哪台发动机好看」（光线关系 / 色彩关系 / 空间关系 / 材质关系 / 天候介质 / 人物状态 / 物理异常），**成组相邻两张禁靠同一机制**；若连出「人+剑+黑白衣+月夜+飞叶」，下一张强制切换至少 2–4 个维度。
- **建筑用可见特征不用朝代标签**（写屋顶轮廓/柱网/台基/栏杆/斑驳铜绿，禁空写「唐宋风」）；**材质物理属性 + 光学响应双写**（例：`aged brown leather with visible grain, catching rim light on worn edges`，禁用空词 `glossy / soft / flowy`）；**光线四变量齐全**（光源类型 + 方向 + 光比 + 色温）。
- **五道场景门禁**：① 尺度（远景人物 ≤3–5%）；② 建筑支撑自洽不混日/欧/旅游牌坊；③ 三层空间可读一图一主奇观；④ 暖色限边光/灯火/夕照不整图橙红、冷色不死黑脏灰；⑤ 零文字/UI/黑边污染。

---

### 8.4 创意前置与迭代纪律：「视觉命题」× 证据继承（MJ v8.2 Prompt Skill A75 / MJ Prompt 3.0 A77）

- **「视觉命题」前置法**（比单纯罗列景物高一维）：一句话说清**缩略图第一眼如何产生观看回报**——合法分两类：**基础意境主导**（删动作仍靠光色空间成立，如「正午硬光把一排拱门切成明暗交替的巨大节奏」）与 **核心装置主导**（某物件本身即构图命题，如「巨大朱红伞面压住白雪，人物只是伞下小比例关系」）。
- **6 维候选评分（1–5 分）+ 批量 2× 审计**：从零构思先写 ≥3 个短命题（批量先备 ≥2× 数量），按 `观看回报 / 画面独立性（去文字是否成立）/ 视觉具体性 / 题材匹配 / 辨识度 / MJ 可执行性` 打分择优，严禁为凑类别保留弱图。
- **两条反教条审美纪律**：① **不把修复经验固化成生成公式**（`off centre / 小人物大景 / 雨雪雾 / 前景遮挡` 仅按需启用）；② **不用相反极端修问题**（太稀疏≠全堆群像，人物太大≠全改孤独单人）。
- **五级证据继承与防单样本污染（Prompt 3.0）**：上下文严分 `用户明确要求 / 用户认可的实际图 / 用户不满的实际图 / 已认可文字构想 / 待验证假设`。**几张认可图的共同点（如都有红灯笼/虚化枝叶）只是观察，不得升级成新图必写公式！** 当用户说「喜欢某张图」，只拆它为何好看，禁擅自挑刺改图；返修只动**一个有因果关联的设计问题组**。
- **洗图三段管线**（互补 §④ MJ→GPT 双站）：`① GPT 先稳复杂构图与多元素 → ② MJ 洗电影光影与胶片质感 → ③ 放大修复（如 ComfyUI/超分）`。

---

### 8.5 奥斯卡电影感补充：肤质四路线、真实拍摄损失与 `QUALITY LOCK`（A78）

- **四条肤质路线速选**（人像选**一条**不混堆）：`自然真实（默认）`（毛孔可见、T区微油光、3S 透光、个体差异）｜ `商业精致`（3S 透光、细致毛孔、眼神锐利）｜ `胶片写真`（暖底色、轻微柔化）｜ `湿感环境`（雨夜/运动水珠、湿润下仍见纹理）。
- **约束预算 & 颗粒按需**：普通单图仅锁 **1–2 个强条件**（特殊机位/手势/强前景），全锁死模型必然崩；**颗粒不是电影感同义词**，干净暗景/高频画面默认无颗粒。
- **真实拍摄损失 7 选 1–3**（治无菌假图，禁全面降质）：`焦点略软 / 局部运动模糊 / 光源邻近高光扩散 / 暗部略闷 / 杂乱真实反光 / 姿态不完美 / 边缘轻微色散`。
- **`QUALITY LOCK-T2I` 中画幅母版级声明**（挂于自然语言提示词末尾，与肤质/损失协同——**锐利的是结构，保留的是毛孔与胶片颗粒，打击的是压缩噪点/色带/过锐 halo**）：
  `medium format detail, high micro-contrast, physically-based lighting, tack-sharp focus on hero structure with natural DOF falloff, deep color depth, smooth highlight roll-off, clean dark anchors; Avoid: digital noise, jpeg artifacts, color banding, pixelation, oversharpening halo.`
- **状态资产物理铁律 & 15 次止损**：「**一张图永不完整过模型两次**」（避免链式重绘退化，坚持单一衍生源）；单图 `15–20 次` 仍不收敛立即停止堆词，转为重构图 / 改光线 / 换角度。

---

### 8.6 真实感写真补充：CCD 器材覆盖、抓拍四步法与 5 大实测失效模式（A75）

- **三层可复用规范架构**：`主风格（配色/质感/光影/服装/构图/姿态/妆发/色调/要点/避雷 10 项） → 子分支（标继承与偏离） → 可叠加器材（默认 CCD 卡片机；冲突以器材为准，选胶片/微单则切回标准动态范围）`。
- **禁止「站直朝镜」定妆姿态（每张抓拍须至少命中 ≥2 项）**：重心偏移（坐/倚/迈步） / 躯干肩线 30–70° 侧转 / 视线偏离镜头 / **双手各负其责** / 与环境产生物理压痕交互 / 动作停在进行时中间帧。
- **抓拍四步法（每 Step 选 1–2 条，同批次严禁重复）**：
  1. **收住表情**：刚说完话嘴未全合 / 视线越过镜头落向远处 / 被风吹眼轻眨 / 低头看手中物。
  2. **未完成姿态**：一只脚刚离地 / 肩已转胯未转 / 单手拽滑落包带 / 拨开枝叶手尚搭门把。
  3. **双手任务 + 道具遮手防多指**：左手拽包带右手捏纸袋绳（纸袋/杯套/花束/伞柄**天然遮挡部分手指**，既增生活感又大幅压低多指畸变率！）。
  4. **刻意不完美**：几缕碎发横眼 / 衣领一侧带歪 / 一只鞋带松开 / 袜口微高低 / 裙摆沾草屑。
- **5 条真实出图实测失效模式与硬对策**：
  - **A. CCD 涂抹降噪诱发瓷娃娃脸** → 必追加：`涂抹降噪仅作用于背景与暗部噪点，面部与身体保留真实毛孔、绒毛、眼下细纹与自然微小油光，绝不磨皮成瓷娃娃`。
  - **B. 精确荷兰角 prompt 失效**（要求 20° 模型只给 2–5°）→ 正常水平出图，**后期做刚体旋转 + 中心裁切**；只要「不安感」改用语境词「随手抓拍、水平线略歪」。
  - **C. 逆光模型惯性硬加光锥/金边** → 须三连压制：① 禁止词置 **prompt 最前**；② 指定替代光源「阴天浓荫均匀漫射柔光」；③ 压低一档曝光且背景为均匀暗树荫。
  - **D. 赤脚为弱区易肿胀畸趾** → 优先穿鞋或裁出画面；必拍赤脚则逐趾写明「每只脚五根脚趾，方向正确不肿胀」。
  - **E. 商品平铺/挂拍幻觉加衣架** → 明确写「不得出现衣架、挂钩、模特、支架或任何承托物」，并先清除原图文字/logo/色卡残影。

---

### 8.7 GPT Image 2.5 通用工程规格与蒙版重绘纪律（B47 · 去私有平台绑定）

- **底层能力与规格上限**（`gpt-image-2.5-sunburst` / 通用 API 适配参考）：
  - 质量档 `quality`：`auto / low / medium / high / xhigh / max`（常规推荐 **`medium`**，升档先提示消耗）。
  - 分辨率 `size`：**宽高须为 16 的倍数**（2K 常用：竖版 `1152×2048` / 横版 `2048×1152` / 方图 `2048×2048`）。
  - 背景 `background`：`auto / opaque / transparent`（透明底必配 `png` 或 `webp`）；最多 **`16` 张**参考图融合、`n = 1–10`；局部蒙版 `--mask` 为同尺寸 PNG，**透明区域 = 待重绘区域**。
- **稳定性与抽卡红线**：① 复杂动作拆「起始状态 → 动作 → 结果状态」，单张图禁同时要求三状态；② 首帧图必写清「当前动作尚未发生的起始状态」防模型提前画结果；③ 手脚/门扇/屏风/视线遮挡单独验收；④ **接口失败最多针对同一错误参数重试 1 次；成图不满意严禁自动连抽，交用户选择**；⑤ 密钥一律走运行时环境变量注入，禁写入 prompt 或命令行。

> **衔接说明**：`06` 主体 ①~⑦ 保持不变——**构思阶段用 §8.4「视觉命题 + 6 维筛选」→ 场景骨架按需选 §4.1 五段论 / §8.2 全英语 `Value map:` / §8.3 东方 8 档配色气候 → 人像肤质与抓拍按 §8.5–8.6 选路线与防失效补丁 → 精修/蒙版/透明底调用 §8.7 GPT Image 2.5 工程规格（或回流 §4.3 稳固四层）**。

---
