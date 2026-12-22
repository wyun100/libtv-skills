# 角色三视图、表情九宫格与 M0/M1/M2 分级母版


---

## 角色资产模板库

### 04 · 核心资产模板全集（4.1–4.6 · 含模板 A–F）

> 返回主入口：``../../SKILL.md`` ｜ 全量附属索引：``../_INDEX.md``
> 完整收录状态汇总表、素材接线单、角色 2×2 英文 4 面板（A）、16:9 中文四格纯图板（B）、三视图与 3×3 表情九宫格（C）、角色六板块档案卡、场景微俯档案卡（D）、9 宫格多角度矩阵（E）、严格锁定重渲染（F）、道具五要素/4 格与群像卡。

---

## ④ 可直接复制套用的核心模板与表格

### 4.1 素材清单状态汇总表 & 《素材接线单》模板

```markdown
> 素材形态：M1（编号占位 · 资产总数 N · 接线单见文末 · 未实际出图验看）

| 序号 | 编号占位 | 资产名 | 资产类型 | 状态/变体 | 优先级 | 当前状态 | 备注 |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| 01 | `{{REF_SC01}}` | @旧茶馆 | 场景 | 默认/夜雨 | ⭐⭐⭐ | ⏳待生成 | 先出空镜母版，再出9宫格 |
| 02 | `{{REF_CH01}}` | @林溯 | 角色 | 常服/战损 | ⭐⭐⭐ | ⏳待生成 | 仅常服出4面板，战损基于常服派生 |
| 03 | `{{REF_PR01}}` | @缺口短刀 | 道具 | 完好/崩口 | ⭐⭐⭐ | ⏳待生成 | 归属 @林溯 |
| 04 | `{{REF_VO01}}` | @林溯音色 | 音色 | 默认 | ⭐⭐ | ⏳待生成 | 独立文本/TTS，不入画面 |
```

> 状态枚举固定：`⏳待生成` / `🔄沿用已有` / `✅已生成` / `❌待确认`。

**《素材接线单》模板（M1/M2 交付必备）**：

| 资产编号 | 类型 | 只控制什么（继承范围） | 不控制什么（隔离范围） | 挂载建议 |
| :--- | :--- | :--- | :--- | :--- |
| `{{REF_CH01}}` | 角色4面板 | 五官骨相、发型、常服剪裁材质、身材比例 | 不带入灰底棚拍光与站姿、不作首帧构图 | 挂身份参考槽 |
| `{{REF_SC01}}` | 场景空镜 | 空间拓扑、固定结构、材质、主光逻辑与影调 | 不冻结固定广角机位、不包含人物 | 挂场景/光色权威槽 |
| `{{REF_PR01}}` | 道具4格 | 轮廓比例、材质磨损、核心识别符号 | 不决定持握姿态与场景光照 | 挂道具参考槽 |
| `{{REF_VO01}}` | 音色参考 | 仅提取说话人音色 | 不采用样句台词内容与环境底噪 | 挂音频参考槽（仅说话镜引用） |

---

### 4.2 角色资产三大版式选型表

| 版式 | 画幅 | 格数与排布 | 适用场景与优势 | 关键硬纪律 |
| :--- | :---: | :--- | :--- | :--- |
| **A. 2×2 角色 4 面板（国际/GPT 生产正主）** | `9:16` / `1:1` / `16:9` | 上左 `FACE FRONT` / 上右 `FACE SIDE` / 下左 `BODY FRONT (NO FACE)` / 下右 `BACK` | 双参考拼装（脸图+无头服装图）最稳；视频端挂锚一致性最高 | `#808080` 纯灰底 + `5000K` 均匀平光；下左采用**下巴下切边头出画**防错脸 |
| **B. 16:9 四格纯图板（国漫/漫剧工业版）** | `16:9` | 1 面部特写 + 3 无脸全身（正/90°侧/背）+ 图底声纹波形条 | 保全身头身比最稳，兼容 TTS 音色速览交接 | **头完整入画但面部空白（禁写马赛克/无头）**；全身含鞋不裁脚；除图底 `≤8词` 英文音色标签外零文字 |
| **C. 官方三视图 + 3×3 表情九宫格** | `16:9` / `1:1` | 三视图：左 47% 正侧背全身 + 右 53% 2×3 六视角头肩；表情格：3×3 九等分 | 角色工作室建档、精细表演戏、多角度特写密集项目 | 九格固定表情行序齐全各异；三视图仅这 9 个视图，不增第 10 格 |

> **选型口诀**：跨模型视频投喂首选 **A（英文 4 面板）**；国内中文模型且重头身比与音色交接选 **B（16:9 四格）**；需要大角度头肩旋转与强微表情演技库追加 **C（三视图 + 表情九宫格）**。

#### 模板 A：角色 4 面板 2×2 全量英文生产版（直接复制，替换 `[ ]`）

```text
CHARACTER SHEET — [NAME], [AGE], [one-line identity & temperament]. 2x2 grid, four equal panels, thin gutters, same [man/woman/person] in every panel. Small panel labels in corners: "FACE FRONT / FACE SIDE / BODY FRONT / BACK".

REFERENCE ANCHORS (omit this block when generating from scratch): {{REF_FACE}} is the ONLY source of face, head, ears and hair ([eye shape/colour], [hair + fringe + headpiece]). {{REF_CLOTHES}} is a headless garment reference and is the ONLY source of clothing, shoes and body proportion; never take or invent a face from it. Every facial detail follows {{REF_FACE}} consistently.

Panel 1 (top left) — FACE FRONT: head-and-shoulders close-up, directly toward camera, eyes looking straight into the lens, calm neutral standby expression.
Panel 2 (top right) — FACE SIDE: same head-and-shoulders scale, clean [90-degree profile / slight three-quarter turn], same face, same hair behavior.
Panel 3 (bottom left) — BODY FRONT (NO FACE): full-body standing view from neck down to shoes. The panel's top edge cuts horizontally just below the chin so the head is outside the frame — no eyes, nose, mouth, or glasses visible. Natural floor margin below shoes.
Panel 4 (bottom right) — BACK: full rear standing view, same standing spot and height as Panel 3, head to shoes fully inside frame, showing [back hair / collar / seam / signature item visible from behind].

Subject: [skin tone], matte natural skin with subtle visible pores and light imperfections, only a subtle hint of fatigue in the eyes (no heavy dark circles or hungover look), [brows, eyes, nose, lips, distinguishing mole/scar with exact left/right side], [hair texture & length]. Expression: none — blank, composed standby face, mouth closed; personality is carried by clothing and posture, not theatrical facial expression.

Wearing: [garment silhouette, exact muted colour + structure details, sleeves/hem length, collar/fasteners], [trousers/skirt], [footwear], [signature wearable items — identical in every panel, visible back view specified]. Material direction: [engineering-clean / lived-in matte cotton / worn brushed leather — never glossy commercial finish].

Posture: upright A-pose, shoulders level, arms relaxed slightly at sides, natural weight, no gesture.
Studio setup (all four panels identical): seamless flat neutral mid-grey backdrop (#808080), soft even neutral-white front light (5000K), low contrast, gentle natural contact shadows only under the feet. Zero colour cast, zero rim light, zero dramatic shadows, zero vignette, identical exposure across all four panels.

AVOID —
FACE: no beauty-filter skin, no glossy TV-drama complexion, no idol pretty-boy/plastic makeup, no face drift between panels, no face in Panel 3, no fifth panel.
BODY: no pose change, no clothing redesign, no added handheld props, no cropped feet/shoes, no height change.
LIGHT: no warm or cool tint, no directional key or rim light, no ambient colour spill, no exposure jump.
FORMAT: no environment background, no second person, no heavy frames or banners, no text beyond small corner panel labels, no watermark.

Photoreal production character sheet, real matte skin and fabric weave, identical character identity across all four panels.
```

> **提示**：已有单张正面定妆照转 4 面板且严禁任何美化时，在顶部追加：`CRITICAL PRESERVATION OVERRIDE: The uploaded reference is the ONLY design source. NO beautification, NO face slimming, NO enlarged eyes, NO skin smoothing, NO redesign.` 并保持单硬主光/中性灰棚拍一致。

#### 模板 B：16:9 中文四格纯图板（防 5 格 · 单一面部锚点 · 含声纹锚）

```text
16:9 横幅角色设定纯图板，全图严格共 4 格，不设独立大主图、任一视角不重复、不出现第 5 格（no fifth panel / no different face），浅灰白纯色无缝背景（#808080 或浅灰），均匀中性平光，细窄白边分隔。
- 第1格（面部特写）：正面头肩特写，直视镜头，常态中性闭唇神态，唯一可辨识面孔；锁定五官十项：[脸型/轮廓/眉形/眼型瞳色/鼻梁鼻翼/唇形/肤色质地/痣疤左右位置/发际线发型/年龄感]。
- 第2格（正面全身·无脸）：正面端正站立（真人 6.5–7.5 头身，头顶至鞋底完整入画、脚下留白），头部完整在画内但面部平滑无五官细节，仅展示全身服装结构、腰带层次与鞋履。
- 第3格（90°侧面全身·无脸）：严格正侧面端正站立，与第2格等高脚齐，头部完整在画内面部平滑无五官细节，展现服装侧面剪裁、体态厚度与发型轮廓。
- 第4格（背面全身·无脸）：严格背面端正站立，与第2格等高脚齐，头部完整在画内，展现后脑发式、后领缝线、背部标志物与鞋跟高度。
服装与随身穿戴：[颜色/款式/面料织纹/旧化程度/配饰，四格严格同一套；不手持独立道具，不带外部场景]。
图底横向细节条：左侧绘制一条极简声纹波形图形（视觉一致性锚，非文字），右侧仅标注一行英文音色速览标签：[≤8词英文标签，如 male 30s, low, warm, measured calm]。
画面纯净：除图底英文音色速览标签外零文字（不标视角名、角色名、编号、水印、UI），自然哑光皮肤与织物纹理，柔和边缘，避免油腻蜡光、避免过锐堆料与多余人物。
```

> **绝对禁词提醒**：用户口述「脸打马赛克」必须转译为「头部完整在画内、面部平滑无五官细节」——**严禁把 `mosaic / pixelated / 马赛克 / 打码 / 无头 / headless` 字面写进提示词**。完整版 2–4 句英文音色描述（Voice Description）**不入图**，单独作为纯文本交付给配音/TTS。

#### 模板 C：三视图组合板 & 3×3 表情九宫格 & 音色样句（官方标准）

- **16:9 三视图组合板**（仅 9 视图，不增减）：`16:9 白底设定图，均匀柔光，严格按同一造型保留各侧结构。左侧约 47% 排列正、侧、背三张全身视图，中性站姿、等高、脚底对齐且头鞋完整；右侧约 53% 排列 2×3 等大头肩像（上排：正面、左 3/4 正面、侧面；下排：背面、右 3/4 正面、正面微表情）。纯白无缝底，无文字水印，无额外人物。`
- **21:9 快捷设定板**（部分工作流适用）：`右侧角色头部清晰特写 + 左侧全身正/侧/背三视图，纯白无缝背景。`
- **3×3 表情九宫格**（行序固定，交付前核对 9 格齐全各异）：
  - 第 1 行：`平静闭唇` ｜ `浅笑嘴角微扬` ｜ `生气压眉抿嘴`
  - 第 2 行：`难过眼神低落、嘴角下垂` ｜ `大笑露齿抬颊` ｜ `哭泣眉头内收带少量泪水`
  - 第 3 行：`惊讶抬眉睁眼、嘴微张` ｜ `厌恶皱鼻抬唇` ｜ `害怕担忧抬眉内收、嘴唇绷紧`
- **音色样句规范**（不入图，供 TTS / 音色锚点创建）：`声线：<性别 + 年龄感 + 音高 + 音质 + 共鸣 + 语速/停顿特征>。样句：「你好，很高兴认识你。今天想和你聊聊接下来的计划。」`（外语角色用同义译文；TTS 标签如 `male_30s, baritone, calm, slightly raspy`）。

---

### 4.3 角色档案卡六大板块（文本建档标准）

```text
【角色档案卡】#序号｜@角色名（别名/昵称）
身份定位 / 年龄段 / 性别 / 体态（身高·体型·头身比） / 气质关键词(3-5词) / 出场场景 / 关联道具# / 状态变体列表
板块一·五官形象（身份锁死）：脸型/轮廓/眉眼瞳/鼻唇/皮肤质感/痣疤精确左右位置/常态表情 + [中英提示词]
板块二·发型：发色/发长/发质/样式/刘海/发际线/发饰 + 剧情变体 + [中英提示词]
板块三·服装：默认造型（剪裁/材质/色彩/层次/鞋履）+ 场景变体 + [中英提示词]
板块四·妆容：底妆/眉眼唇/修容/特殊伤妆 + [中英提示词]
板块五·随身配饰（仅贴身小件，独立武器归道具表）：常驻/限定 + [中英提示词]
板块六·音色提示词：类型/质感/语速语调/口音 + TTS英文标签 + 固定样句
【原文依据索引】直接引述原文句；推导项标注 [推导]
```

---

### 4.4 场景资产模板：大白话档案卡 + 空镜 Plate + 9 宫格矩阵 + 锁定重渲染

#### 模板 D：场景正面全景微俯视档案卡（提取阶段核心）

```text
【场景图档案卡】#序号｜@场景名（默认版本｜变体：如_夜雨/_破败）
内外景 / 地点 / 时间+季节天气 / 出现场次 / 风格基调（写实默认 ARRI ALEXA 65/35/Mini LF + Signature Prime；非写实改对应风格标签）
【正面全景微俯视大白话描述】（核心，一段连贯文字禁文学腔）
观察者站在场景正前方、视角微俯约 15–25°，一次看全整个空间。先写眼前地面/近景 → 从左到右铺开中景固定陈设与出入口 → 由近及远推纵深 → 收在光源位置、色温方向与氛围。[某位置]摆放道具#XX（不展开描述可移动道具）。
【光线五问】（严禁无来源光）① 光源是什么 ② 从何而来（方位+高度角） ③ 色温（如 2700–3500K 暖 / 5600–7500K 冷 / 冷暖对比） ④ 光比与阴影落点 ⑤ 氛围情绪。
【环境要素】空间类型与尺度 / 主体结构与材质 / 固定视觉符号 / 主辅强调色 / 氛围动态（尘/雾/雨/风） / 人物处理（默认空场景无人）。
【关联索引】场景内道具# / 常驻角色# / 原文依据索引
```

#### 模板 E：场景 9 宫格多角度矩阵（16:9 · 2 选 1 模式 + 标注降级）

```text
【场景定位】@场景名 — [风格分支：真人写实电影感 / 3D写实CG / 2D手绘赛璐璐]，16:9 横幅场景参考板，全图严格共 9 格（3×3 等大网格，细白分隔），无人空镜（deliberately empty, no people, no silhouettes），仅呈现空间结构、固定陈设、材质与环境光。
【九宫格内容分配】（模式A-多机位全景覆盖，或 模式B-同场景关键子区域拆解；色温与光向全 9 格严格统一，不跳变）
1 正面建立全景（主视角基准） ｜ 2 左前方 45° 斜视全景 ｜ 3 右前方 45° 斜视全景
4 反向回看全景（补齐门窗对侧）｜ 5 室内/场内核心区域中景 ｜ 6 俯视鸟瞰结构图（15°–45°看清动线与出入口）
7 关键固定地标近景 ｜ 8 地面/墙体材质与接缝细节 ｜ 9 出口/通道/纵深端头视角
【统一光学与光照】统一 50mm 等效自然透视（全景格按需放宽至 24–35mm 且不畸变），物理动机光：[写死光源类型/方向/色温/光比]，DARK AREAS ARE NOT PURE BLACK（暗部保留层次纹理），所有 9 格共用同一套色板与时间天气。
【参考场景锁定模式】（有母版图时开启，锁强度建议 0.7–0.85）：以参考场景母版图作为唯一空间结构、材质年代与光源依据，严禁擅自增删门窗、搬移固定家具或改变主色调。
【标注降级条款】画面格内尽量不渲染复杂中文标题；仅在每格左上角标极小数字编号 1–9（若模型易乱码，改完全无字纯图板，改由图外文字对照表索引）。
排除项：人物、路人、剪影、动物、现代穿帮物、文字乱码、水印、过锐 HDR 感、塑料反光。
```

#### 模板 F：工具 B — 已定稿场景严格锁定重渲染（构图不变只提光影质感）

```text
Re-render this reference image with the scene content strictly locked: composition, objects, figures, spatial layout, perspective, and camera angle must remain exactly identical to the original — no new elements added, no elements removed. Apply only three enhancements: 1. Light & contrast: a clear motivated key light direction, shadows pushed deeper while retaining readable detail, layered highlights without clipping, the overall light ratio widened for dramatic tension. 2. Material detail: every surface follows physical truth — rough surfaces show grain, metal catches worn anisotropic highlights, glass carries correct reflections, fabric shows fibers following the folds; detail appears only on meaningful surfaces, never smeared evenly across the frame. 3. Cinematic feel: rich, nuanced color gradation with natural transitions, deep and clean shadow tones, a sense of optical depth in the space, like a single frame extracted from a feature film. Avoid: altered composition, added elements, plastic-looking surfaces, oversaturation, over-sharpening, halo bloom, dirty texture buildup, watermarks.
```

---

### 4.5 道具五要素卡 + 4 格道具设定图模板

**五要素卡片**（文本档案）：`① 整体外型与比例参照（如「约等于成人前臂长」）｜② 主辅材质与做旧磨损｜③ 主辅配色与识别点（铭文/缺口/裂痕/贴纸）｜④ 使用方式与佩戴位置（手持/左腰/背负）｜⑤ 状态变化轨迹（完好→崩口→沾尘）`。附制作优先级：`⭐⭐⭐ 主角核心/反复特写` / `⭐⭐ 重要配角` / `⭐ 背景一次性`。

**16:9 道具 4 格设定图模板（保留左上角道具名标注 · 严禁人手）**：

```text
16:9 横幅道具设定图，全图严格共 4 格（2×2 等大网格，不设独立大主图，同一视角不重复，不出现第 5 格），纯白或浅中性灰无缝背景，柔和均匀棚拍光，左上角清晰标注道具名：[道具名]。
- 第1格（正面视图）：完整正视轮廓，结构对称与比例清晰。
- 第2格（45°侧视图）：展示厚度、连接结构、侧面开槽与立体起伏。
- 第3格（顶部俯视图）：展示顶部细节、开口/柄端/平面纹理与布局。
```


---

## 视觉锁死与特征锚点技法

### 04 · A/B/C 级高价值遗珠精华补充（原 §八 完整存档）

> 返回主入口：``../../SKILL.md`` ｜ 全量附属索引：``../_INDEX.md``
> 完整收录原创捏脸三庭五眼绑定表、选角准入与反姐妹脸/肤色中性白平衡补丁、Cast Builder 正交路由、一卡四像 Spec/Hero 分家、精确罗盘 3×3 与 `--two-pass` 分步法及离线 Pillow+numpy 精灵图管线。

---

## 八、A/B/C 级高价值遗珠精华融合补充

> **本轮定位（v1.1-fused 增量）**：在不改动 ①~⑦ 既有体系的前提下，从全库 A/B/C 级视觉资产遗珠中萃取 **7 项独有增量模块**，补齐「**从零原创捏脸骨相公式 → 多素材选角与反姐妹脸/肤色中性硬锁 → 资产状态机证据闸门 → 五维层次与 Spec/Hero 分家 → 精确罗盘 3×3 方位锁与双pass九宫 → 离线轻依赖像素化/抠图后处理**」全盲区。

### 8.1 本轮新增遗珠来源清单（7 项）

| 遗珠名称 | 等级/分数 | 独有增量贡献 | 衔接既有章节 |
| :--- | :---: | :--- | :--- |
| **原创AI角色捏脸 Skill** | A79 | 三庭五眼比例→气质绑定表、「一个强项两处辅助」五官主次律、5 类五官冲突黑名单、胸像/不微笑/明亮伦勃朗双向锁 | 前置于 §4.2 角色 4 面板/三视图建脸阶段 |
| **Character Casting Studio 人物选角工作室** | A79 | 3 类互补素材准入门槛、批量身份多样性矩阵（≥5 维差异）、v1.1 参考距离等级 2 替换律、选角卡双焦段分工、v1.1.1 肤色中性白平衡与环境色分离补丁 | 补强 §4.2/§5.5 同阵营防撞脸与 §5.4 防油律 |
| **Cast Builder 通用角色资产** | B64 | 两条正交路线（Mode 0/1/1B/2/3/4 × DIRECT/PROMPT_ONLY）、能力闸门、五级状态机证据链、未知字段禁脑补与三款公开模型职责表 | 细化 §② M0/M1/M2 与 §③ Step 2 生命周期 |
| **一卡四像 · 角色设定卡转人物图片资产** | A78 | 三重人设裁决权、五维层次（L1a–L5）、Spec/Hero 参数严禁串用、按材质族反推布光、随身器物联动与 18 条否决项/例外先行 | 补强 §4.3 档案卡、§4.5 道具衔接与 §⑥ 验收 |
| **环境场景提示词升级（东方神话写实 · 3×3）** | A79 | 罗盘精确方位角 3×3 矩阵（含正中上帝 90°）、圆周同高同半径机位锁、立面占比红线与十段场景骨架 | 增强 §4.4 模板 E（由通用多视角升级为几何圆周锁） |
| **场景九宫格一键生成** | A68 | `--two-pass` 分步一致性工作流（空镜→平面图→双参考九宫格）与「专属遮挡区域」提前补全清单 | 补强 §4.4 模板 E 与 §5.1 未知区域防幻觉 |
| **精灵图风格迁移** | B47 | 零重依赖离线脚本管线（`Pillow + numpy`：`preprocess` / `NEAREST+MEDIANCUT` 像素化限色 / 角落取样透明抠图，终点仅静态图） | 扩展 §③ 下游轻量化静态衍生资产 |

---

### 8.2 原创捏脸骨相配方：三庭五眼绑定表 & 五官主次律（原创AI角色捏脸 Skill · A79）

当从零构建**原创非明星/非网红脸**作为 `{{REF_FACE}}` 时，在进 §4.2 模板 A/B 前先完成以下四步公式：

#### (1) 脸型与三庭五眼 → 气质绑定速查表

| 调节维度 | 偏向选项 A → 对应气质 | 偏向选项 B → 对应气质 | 网红化雷区 |
| :--- | :--- | :--- | :--- |
| **脸型** | 圆脸 / 短圆鹅蛋脸 → 亲和、少女、生活感 | 偏窄鹅蛋脸 / 长脸 → 清冷、成熟、克制；方脸 → 理性、力量感 | 下巴过尖（锥子/蛇精脸） |
| **中庭长度** | 偏短 → 年轻、亲和、柔软 | 偏长 → 成熟、冷静、疏离 | 短中庭 + 过高鼻梁 = 网红脸 |
| **眼距** | 略宽 → 松弛、无辜、柔和 | 略窄 → 集中、锐利、清冷 | 眼型过大成娃娃滤镜 |
| **眉眼间距** | 自然适中 → 舒适、亲近 | 偏近 → 压迫感、攻击性、英气 | 压低同时配锐利长钩鼻 |
| **下庭/颧骨** | 下庭偏短、颧骨柔和 → 减龄 | 下庭自然/略长、微颧骨 → 骨相感、冷感 | 过高颧骨失衡或年龄混乱 |

#### (2) 「一个强项 + 两个辅助」铁律与 5 类五官冲突黑名单
- **一张脸只允许一个最突出记忆点**，其余五官退居辅助（防全强项堆出攻击性假脸）。
- **必须规避的 5 类冲突**：① 狐狸眼 + 钩鼻 + 尖下巴（反派巫婆感）；② 大圆眼 + 超薄唇（幼态/成熟打架）；③ 娃娃脸 + 强下颌（年龄混乱）；④ 短中庭 + 过高鼻梁（网红脸）；⑤ 眼鼻唇全写强项（审美疲劳、无记忆锚）。

#### (3) 直接套用：胸像定妆照双向锁块（追加至原创捏脸 prompt）

```text
[画面锁] 胸像特写定妆照，仅拍摄头部、肩颈、锁骨至胸口上方区域，面部占主要面积；背景为干净纯灰/浅灰影棚，无杂物。
[光线二选一]
- 方案A（明亮微结构）：整体曝光明亮通透（非暗调不压黑），主光自左前上方射入，右侧脸颊仅保留一层浅而干净的轻微伦勃朗三角阴影，弱补光保暗部细节，用于展现鼻梁/颧骨/下颌骨相。
- 方案B（纯素颜零阴影基底）：纯正面均匀日常漫射光，两颊无明显明暗差，全程素颜无妆（无口红/眼影/眼线/修容/假睫毛/美瞳），原生眉与裸唇，适合作为跨妆容换装建模底图。
[负面补丁]
- 胸像必加：全身照，七分身，半身过远，腰部入镜，腿部入镜
- 不微笑必加：微笑，露齿笑，甜笑，夸张笑容（正向同步写：嘴角自然平直，眼神沉稳克制）
- 明亮影棚必加：暗调，低曝光，压黑，硬阴影，哥特风
- 原创必加：明星脸，网红脸，撞脸，真实人物相似脸，影视角色相似脸，锥子脸，蛇精脸
```

---

### 8.3 选角准入、反姐妹脸矩阵与肤色中性白平衡补丁（Character Casting Studio · A79）

#### (1) 生产级三类互补素材准入门槛 & v1.1 参考距离三级规则
- **拒绝纯文本通用脸**：电影/商业/选角级资产至少重组 **3 类互补素材**并建映射（`素材A = 颧骨与眉骨结构；素材B = 发质与皮肤细节；素材C = 服装结构；素材D = 光线与材质`），无素材仅可标「探索草稿」。
- **默认参考距离 = 等级 2（同类型原创角色）**：第一眼同类型、第二眼明确是另一个人——必须 **至少替换 ≥3 个五官结构字段**（脸型/眼型眼距/双眼皮/眉骨/鼻部/唇比例/下巴/颧颌）+ **至少替换 ≥1 个身份锚点**（痣位/眼型/嘴角/发际线/分缝）+ **新增 2–3 个新记忆点**。（等级 1 仅用于同一角色变体；等级 3 仅参考气质。）
- **批量身份多样性门槛**：多角色同批次建 **身份矩阵**（12 字段），**相邻两角色至少 5 个维度不同**；严禁反复套「鹅蛋脸+黑长直+杏仁眼+高颧骨+中性脸」；提示词显式声明：`各自独立、明显不同的个体，不是姐妹、不是双胞胎、不是同一张脸`。

#### (2) 选角卡双焦段镜头分工（仅在多视图/选角卡版式启用）
- **全身正/侧/背**：`50–70mm` 编辑镜头感，`f/4–f/5.6`，比例与服装结构清晰可读。
- **面部特写**：`85–105mm` 人像镜头感，`f/1.8–f/2.4`，眼部精准对焦、浅景深，**背景必须虚化为大色块与模糊结构**（禁清晰货架/窗户/家具干扰）。

#### (3) v1.1.1 清洁电影感肖像与肤色中性白平衡补丁（直接复制，强治东亚蜡像脸/暖光污染）

> 总原则：**人物可以粗粝，摄影必须干净；环境可以昏暗，脸必须清楚；皮肤可以不完美，但不能显脏。**

```text
[正向硬锁]
clean cinematic exposure, face clearly readable, controlled contrast, readable facial planes, neutral white balance on skin, accurate skin tone, environmental color separation, very low facial specular reflection, natural semi-matte skin, subtle pores, fine detail without dirt, believable under-eye texture, subtle facial asymmetry, polished commercial photography, refined lens rendering

[反向硬锁]
no underexposed face, no crushed facial shadows, no blacked-out eye sockets, no muddy contrast, no dirty-looking skin, no grime texture, no excessive skin grain, no harsh sharpening, no yellow cast, no orange cast, no amber skin, no golden skin, no warm color grade on face, no tungsten spill on face, no green/cyan/magenta color spill on face, no waxy skin, no oily forehead, no glossy cheeks, no shiny nose bridge, no porcelain skin, no glass skin, no dewy skin, no beauty-filter finish
```

*(冲突裁决优先级：`角色气质 > 身份记忆锚点 > 真实人类骨相 > 参考距离 > 皮肤质感 > 妆容 > 商业完成度`。)*

---

### 8.4 正交路由、资产状态机证据链与模型职责表（Cast Builder · B64）

- **两条正交维度**：
  - 资产模式：`Mode 0`（新角色定脸与身份卡） / `Mode 1`（服装定妆） / `Mode 1B`（单一区域造型细节卡） / `Mode 2`（三格角色表） / `Mode 3`（高精度面部特写） / `Mode 4`（双参考换装）。
  - 交付方式：`DIRECT`（仅当前环境存在可核验真实出图工具时） / `PROMPT_ONLY`（无工具/能力不匹配时自动回落，显式标注「尚未调用模型」）。
- **五级证据状态机（禁止跳级）**：`spec_locked → prompt_ready → submitted → candidate_received → user_approved`。**未获 `user_approved` 的候选图严禁直接进入 Mode 1 服装基准或 Mode 2 多视图。**
- **未知字段严禁脑补**：用户未指定的发色、脸型、眼色或永久标记，核心锁定项一次性合并追问；其余写「未指定，最终 Prompt 省略」，**禁止用「自然/标准/普通」替用户私自造五官或加纹身首饰**。
- **三款公开图像模型职责分工（勿用一段万能 Prompt 硬套三模型）**：

| 公开模型 | 默认承担职责 | 默认不承担 |
| :--- | :--- | :--- |
| **Nano Banana Pro**（`gemini-3-pro-image`） | 标准身份卡、服装基准、三格角色表、双参考换装 | 不替用户选择候选脸 |
| **GPT Image 2 / 2.5** | 候选脸探索、造型细节卡、面部特写（用户指定时替代） | 未经确认不静默替代主路线 |
| **Midjourney V8.2** | 无参考图候选脸与审美方向探索 | 默认不产权威身份卡，不担 Mode 1/2/4 |

*(注：若在画布/平台内执行，以《通用媒体规格（2026-12-19）》可用节点名为准；严禁在通用提示词中夹带私有平台别名。)*

---

### 8.5 一卡四像进阶体系：五维层次、Spec/Hero 分家与材质反推布光（一卡四像 · A78）

- **三重人设裁决链**：`角色设计师（形制/环带/量纲/随身器物） > 摄影师（布光/角度/构图/L2/L3）`；**艺术总监不画图，持有否决权**。打回时必指明「删哪一层 / 升哪一档」，禁笼统说「加点层次」。
- **Spec 与 Hero 两类出图目标严禁串用**：

| 资产类型 | 默认画幅 | 目标档 | 光学与布光要点 |
| :--- | :---: | :---: | :--- |
| 写真全身（形象锚点） | `3:4` | **Hero** | `f/2.8–f/4`，浅景深三层虚实、冷暖双层光出观感 |
| 定妆照全身 | `3:4` | **Spec** | `85mm f/8` 全景深、中性灰 `5000K`、占短边 `70–85%` 交代结构 |
| 设定稿四视图 | `16:9` | **Spec** | 全景深、无脸/无头版、正侧背三线严格对齐 |
| 表情特写 | `1:1` | **Hero** | 高倍近景、出层次与眼神观感 |

*(实测教训：用 Spec 平光追 Hero 观感是人物发闷发灰、纱衣失透的头号根因。)*

- **五维层次（L1–L5）快速核对**：`L1a 跨区阶梯`（领→腰→裙摆高度差）/ `L1b 同区起伏`（袖缘/花边自身高低差）/ `L1c 服装环带径向分区` / `L2 明暗层次` / `L3 虚实层次` / `L4 疏密节奏`（强制**密—疏—密**，禁满屏全密）/ `L5 量纲三档`（主体身形 / 线性构件 / 点状装饰）。**不豁免三项：多视图三线对齐、L5 量纲三档、L3 虚实分层。**
- **克制张力律**：线性构件（发丝/飘带/剑/袖长）禁止靠「加长、加粗、横贯画面」制造焦点，改为「极细 + 透雕/镂空 + 小面积越出」。
- **按材质族反推布光**：发丝→侧逆光出金边；纱衣→透光层次与掠射光显半透；金属配饰→窄条高光非一片死白；皮肤→保留 0.05mm 肌理的匀净哑光。
- **随身器物联动与例外先行**：设定卡须增「随身器物」字段，手持武器/道具出图时写明关键量纲及具象否定式（材质 ≥3 + 形态 ≥3），与道具资产互校；轮椅、残肢、固定面纱/面具、恒定伤疤与非人形物种按原文保留——**不强迫站立、不造缺失肢体、不摘面具补脸、不为非人形生造人类胸肩**。

---

### 8.6 场景九宫格两大增强方案：精确罗盘圆周锁 & `--two-pass` 分步法（东方神话写实 3×3 · A79 / 场景九宫格一键生成 · A68）

#### 方案 A：1:1 罗盘方位角圆周环绕锁（户外大型建筑/仙侠/古建首选）
九格共用**同一机位高度**（默认离地 `1.6m` 眼高）、**同一环绕半径**（按尺度一次写死：春台 `8–12m` / 水苑 `15–25m` / 长廨 `25–35m`）、**俯仰角统一 `0°`**；仅第 5 格为垂直正俯上帝视图（`exact 90°`，约 `60m` 等效）。先写足第 2 格（北向 `0°`）基准稿，其余八格只写继承句与新增可见面：

| 左列 | 中列 | 右列 |
| :--- | :--- | :--- |
| `1` 西北 NW（`315°`） | `2` 北 N（`0°/360°` · **基准格**） | `3` 东北 NE（`45°`） |
| `4` 西 W（`270°`） | `5` 上帝视图 Top-Down（**垂直 exact 90°**） | `6` 东 E（`90°`） |
| `7` 西南 SW（`225°`） | `8` 南 S（`180°`） | `9` 东南 SE（`135°`） |

- **立面占比红线**（保负空间防堵满）：默认建筑立面 `≤15%`、水苑类 `≤25%`、长廨类侧立面 `40%–50%` 且开放侧 `≥40%`。
- **十段场景骨架**：`①镜头画幅 → ②核心主体与环境物 → ③前景点景与留白 → ④空间递进 → ⑤远景空气透视 → ⑥光线 → ⑦色调色彩科学 → ⑧材质 → ⑨氛围参考 → ⑩锁定声明`（必填缺一即退回）。

#### 方案 B：`--two-pass` 分步一致性工作流 + 「专属遮挡区域」（复杂室内首选）
1. 在场景卡新增字段 **`专属遮挡区域`**（提前点名单张空镜看不到的背/侧区，如「书架侧面、丹炉后方、墙角暗格、匾额背面」）。
2. **三步强一致出图**：① 出 16:9 定场空镜母版 → ② **单独生成第 1 格正俯视平面布置图**（标房间轮廓/门窗/家具/动线，作全图唯一空间基准） → ③ 以「平面图 + 空镜图」**双重参考**生成剩余 8 视角（正/背/左/右/左前45°/右前45°/左后45°/右后45°）。

---

### 8.7 离线轻依赖静态衍生管线：精灵图风格迁移（B47 · 仅 `Pillow + numpy`）

当需把已定稿的角色/道具资产转为**像素精灵图 / 透明静态贴图**（**硬约束：流程止于静态图，严禁接视频时间线节点**），可执行以下 3 步零重依赖脚本流程（无需 `opencv` / `scipy` / 私有 CLI）：

1. **预处理**（裁切多余留白 / 二次采样缩放 / 红框标出重绘关注区）：`Image.crop(box)` → `Image.resize((int(w*s), int(h*s)))` → `ImageDraw.rectangle(box, outline=(255,0,0), width=3)`。
2. **重绘模型强确认门**：发起风格迁移重绘前，若用户本轮未指定模型，**必须先询问用户选定生图模型，禁止静默走默认**；提示词保持极简：`把这张图片重绘成 {目标风格} 风格。保持主体形象与姿态一致，只改变画风。输出为静态图片。`
3. **像素化限色 + 透明抠图（核心可复用代码）**：

```python
import numpy as np
from PIL import Image

def pixelize_and_quantize(img: Image.Image, size=None, colors: int = 32) -> Image.Image:
    if size:
        img = img.resize(tuple(size), Image.NEAREST)  # 硬像素边缘，禁双线性模糊
    return img.convert("RGB").quantize(colors=colors, method=Image.MEDIANCUT).convert("RGBA")

def cutout_solid_bg(img: Image.Image, tolerance: int = 30) -> Image.Image:
    arr = np.array(img.convert("RGBA"))
    corner = arr[0, 0, :3].astype(int)  # 左上角采样背景色（纯色底适用）
    dist = np.abs(arr[:, :, :3].astype(int) - corner).sum(axis=2)
    arr[:, :, 3] = np.where(dist <= tolerance, 0, arr[:, :, 3])
    return Image.fromarray(arr, "RGBA")
```

*(验收入口：给定尺寸 `64×64` 须实测像素为 `64×64`；限色 `16` 须实测色数 `≤16`；透明 PNG 角落像素 `alpha == 0`。)*

> **衔接说明**：本第八章与 ①~⑦ 完全兼容——**先用 §8.2/8.3 定原创脸与肤色白平衡 → 按 §8.4 证据链升格 → 用 §8.5 Spec/Hero 分家出齐资产（配合 §4.2–4.5）→ 复杂场景用 §8.6 罗盘/双pass锁空间 → 游戏/贴纸静态化按需走 §8.7**。

---
