# 跨境亚马逊 Listing 副图与 Desktop/Mobile A+ 视觉策划


---

## 产品真实性准则（Product Truth）

### Core product truth and state rules

Read this reference for every invocation.

## Evidence classes

Classify supplied information before creative work:

- confirmed: directly stated by the user or visibly supported by original product files;
- inferred: plausible but not safe to present as fact;
- missing: required but unavailable;
- prohibited: explicitly disallowed or unsupported.

Never promote inferred or missing information into a claim. Confirm marketplace requirements from a current authoritative source when they materially affect the project; store only the project-effective result in state.

## Physical-truth authority

Original user-supplied product files are the sole authority for shape, component count, proportions, materials, texture, color, branding, labels, openings, fasteners, distinctive construction, dimensions, and parameters.

Create a source map in project state. Each high-risk component must point to at least one original source view. If a required surface or mechanism is not visible, record the coverage gap and avoid inventing it.

Each source needs a stable source ID, filename, view, availability, and either an accessible local path or host-stable reference. At every resume, verify accessibility. If a required original is unavailable, stop product generation and request that source again; do not reconstruct from text or an intermediate image.

Competitor references, mood images, approved samples, visual masters, and intermediate generations may guide composition, scene, camera, lighting, action, mood, or graphic language. They never supply product facts.

When a product error requires regeneration, reattach or directly reference the original product files. Do not use a failed candidate or intermediate image as the sole product source.

## Effective requirements

Project state contains one coherent latest-effective specification, not a change log. Resolve the current conversation chronologically:

1. keep user-provided facts, constraints, corrections, approvals, and deliverables;
2. keep an assistant proposal only after the user confirms it, says continue/next, only when the preceding proposal is one unambiguous confirmation candidate with no unresolved hard failure or missing choice;
3. replace only the affected condition when the user makes a local correction;
4. discard superseded requirements from effective state;
5. preserve unrelated confirmed requirements.

Store each correction at the correct scope: project-wide repeated rules in project state; phase rules in phase state; one image/module rules in its project-state item local_rules and matching execution capsule; accidental failures as local repairs.

Increment project_revision for a confirmed change to product facts, claims, project-wide people or scene rules, deliverable specs, set matrix, or visual master. Record revision_reason. A local image repair that changes no project rule increments only that item's revision. Regenerate stale capsules.

## Authority hierarchy

Resolve conflict in this order:

1. original product files for physical truth;
2. validated project state for current requirements and approvals;
3. approved visual master for campaign visual language;
4. current execution capsule for the assigned item.

The visual master cannot overrule product truth. A capsule cannot introduce a fact absent from project state.

## Production truth

- Product truth outranks visual drama and competitor similarity.
- Props and human behavior must be physically plausible, naturally reachable, and relevant to the assigned selling point.
- Copy must be supported by facts and visibly proved by the planned image.
- Technical lines and callouts must attach to true components and endpoints.
- Never approve an attractive candidate that fails a hard fact.

## Project files

Use stable identifiers and matching names across final images, prompts, capsules, and QA:

- 01-Project-Spec: project-state.json, effective brief, approved plan, matrix, wireframes, visual-master record, and validated capsule JSON files;
- 02-Listing-Final;
- 03-APlus-Desktop-Final;
- 04-APlus-Mobile-Final;
- 05-Final-Prompts;
- 06-QA: contact sheets, machine-readable reports, and visual review notes.

Do not overwrite confirmed deliverables without a recoverable new version. For each final item provide the complete image, final generation/editing prompt, and QA result. Distinguish automated file checks from model-reviewed visual checks.


---

## Listing 副图矩阵策划

### Phase: Listing secondary images

Read this reference only while planning, producing, revising, or delivering Listing images.

## Scope and format

Listing scope defaults to secondary images only. Include the white-background main image only when explicitly requested. Default output is 1:1, 2000 x 2000 px, sRGB. Image count follows confirmed project state.

## Resume protocol

Before any Listing action:

1. reload and validate project-state.json;
2. confirm current stage, approvals, active_work, and original product sources;
3. read the current item from the approved matrix;
4. create or refresh its execution capsule and validate it against state;
5. place the capsule immediately before generation or editing.

Do not infer the next item from conversational memory alone.

## Angle, scene, and prop rhythm

State camera side, height, distance, and crop for every image. Adjacent images may not use near-identical three-quarter views with slight rotation. Vary viewpoint only when it improves proof.

Keep campaign white balance, finish, typography, copy colors, icon/callout language, margins, and truthful product appearance unified. Vary room arrangement, furniture, background, light direction, camera, crop, action, and prop state according to real use spaces.

Distinguish product-borne props that prove storage, capacity, access, organization, scale, or use from environmental props that make the space and occasion credible. Prop density follows the claim and usable area. Dimension images are normally prop-free; material or structure close-ups may be sparse.

## Complete sample when Listing is the first requested phase

Follow visual-expression.md for compact direction comparison inside the existing
sample workflow. Complete layout_plan.design before generation, copy it unchanged
into the capsule layout, and transmit it into the actual image/graphics action.
Keep the product's verified proportions independent of canvas shape.

If no visual sample is approved, choose the image that best tests product truth, photography, typography, spacing, props, selling-point clarity, and layout language. Read layout-planning.md, model-tool-policy.md, deterministic-layout.md, and quality-gates.md. If a valid sample already exists from an earlier requested phase, inherit it without another sample gate.

Submit only a complete image with final scene, product, copy, icons/data, layout, ratio, pixel size, and concise QA. The approved sample becomes the visual master.

Record product-to-copy balance, title origin, safe margins, hero/detail relationship, framing and callout treatment, information density, whitespace, reading order, approved qualities, and rejected tendencies in project state. The master governs visual language, not product structure.

## Remaining production

For each item:

1. run capsule preflight;
2. generate or edit using original product sources;
3. add exact typography and technical graphics deterministically;
4. run full-size source comparison and quality gate;
5. update item status and active_work in project state;
6. show only complete passing work.

An internal clean image layer is allowed but is not a separate deliverable unless requested. On revision, update only the relevant project, phase, or capsule field. Repair the failed layer where practical.

## Listing completion

Run the file checker with `--require-icc`, then the contact-sheet script. Review full size, marketplace thumbnail, and mobile-screen preview. For each item, record the existing final file, prompt file, structured QA record, file-check report, identity-comparison file, current ready capsule, and passed file/identity checks before presenting it as pending_review. Set approved only after the specific revision is accepted, with its user_approval receipt; QA alone never approves it. Mark `listing_complete` approved only after every Listing item is approved, then advance to the next requested pipeline stage. If Listing was not requested, do not enter this phase.


---

## A+ 页面排版与移动端适配

### Layout analysis and planning

## Default typography system

Use Arial Bold and Arial Regular unless project state records another approved direction.

| Text level | Listing 2000 x 2000 | A+ desktop 1464 x 600 | A+ mobile 600 x 450 | Default weight |
|---|---:|---:|---:|---|
| Primary title | 90-120 px | 36-50 px | 30-40 px | Arial Bold |
| Subtitle | 40-60 px | 22-30 px | 16-24 px | Arial Regular; bold only for intentional emphasis |
| Body/supporting copy | 30-42 px | 18-26 px | 14-20 px | Arial Regular |
| Core parameter numeral | 56-90 px | 32-46 px | 22-32 px | Arial Bold |
| Icon label | 26-36 px | 16-22 px | 13-18 px | Arial Regular |

Choose within each range according to copy length and composition. Do not go below the minimum to force excessive copy. Use no more than two weights per image. Titles and subtitles normally use no more than two lines. Avoid awkward word breaks, stranded English words, italics, outlined type, and excessive all-caps.

## Analyze competitor visual expression

Treat every supplied competitor image as evidence about how the category communicates visually. Inspect more than copy placement:

- hero-product scale, crop, and focal dominance;
- single-image, split, stacked, grid, collage, and multi-detail structures;
- overall-view, mid-shot, close-up, macro, cutaway, and magnification combinations;
- proportion between the hero image and supporting details;
- how actions, props, arrows, icons, labels, dimensions, and captions prove the claim;
- title location, copy width, alignment, negative space, grouping, and reading path;
- use of natural scene boundaries, color blocks, gradients, masks, frames, dividers, and overlap;
- information density and thumbnail behavior;
- techniques that clarify the offer, and techniques that create clutter or imitation risk.

When several competitors are provided, autonomously select the best transferable principle from each and synthesize a new solution. For example, one source may inform the multi-image structure, another the close-up proof, and another the hierarchy. Do not copy a complete arrangement, distinctive graphic motif, brand asset, exact prop setup, or near-identical combination.

Keep the detailed competitor breakdown internal unless the user asks for it. In the user-facing plan, name only the chosen expression logic and why it suits the assigned selling point.

## Required per-image layout plan

For every Listing secondary image and A+ module, specify:

1. layout family, such as full-scene hero, hero plus details, multi-detail grid, left-right split, top-bottom stack, action plus feature, technical layout, comparison, or pure lifestyle;
2. proportional region map, including approximate percentages for hero, copy, details, icons/data, and negative space;
3. exact role of each image region and which claim it proves;
4. relationship between the overall product and any close-up or supporting views;
5. copy origin, maximum width, line count, alignment, and safe area;
6. reading order from first focal point to final supporting detail;
7. separation method, such as natural negative space, gradient, restrained color block, frame, divider, mask, or overlap;
8. a simple visual wireframe showing the relative positions of product, copy, details, icons, and negative space.

First-phase wireframes belong inside the unified planning confirmation. Expand later-phase wireframes just in time within the already confirmed strategy; request a new decision only for a material change of direction. It is a composition check, not a separate approval stage and not a finished design.

### Standard wireframe schema

Every wireframe must show:

- the final aspect ratio and canvas boundary;
- safe-area boundary;
- hero-product region;
- primary-title and subtitle regions;
- detail-image regions;
- icon/data/callout region when used;
- intentional negative-space region;
- approximate percentage for each region;
- numbered reading order.

Use the same simple visual grammar across the planning package. A prose-only statement such as `product left, copy right` is not a wireframe.

### Flexible composition ranges

Use these as judgment guides, not fixed templates:

- the main proof image, which may be a component close-up, commonly occupies about 50-75% of the useful canvas;
- the main copy region commonly stays within 25-30%;
- the primary proof must remain visibly more important than supporting context;
- one image commonly uses one to three supporting detail views;
- copy, hero, and supporting proof should form a clear hierarchy;
- pure lifestyle, technical, comparison, and other justified treatments may depart from these ranges, but the plan must explain why.

## Build layout rhythm across the set

Choose layout families according to the selling point rather than forcing all images into one template. Deliberately vary suitable treatments across the set, including full-scene, hero-plus-detail, multi-detail, split, stacked, action, technical, and pure-lifestyle layouts when relevant.

For A+ page planning, read visual-language-library.md and select one primary
page-rhythm model or document why a custom rhythm is necessary. The model governs
decision progression, not fixed module geometry. Every adjacent module must add a
new buyer-relevant proof, objection resolution, choice or use outcome.

Unity comes from the locked photographic finish, typography, copy colors, spacing discipline, framing/callout language, margins, and product truth. Variety comes from composition, scene, camera, crop, action, information density, and visual-proof method.

## Lock the layout language from the sample

After the complete sample image is approved, record:

- product-to-copy area balance;
- title origin and safe margins;
- hero/detail relationship;
- frame, color-block, gradient, mask, connector, and callout treatment;
- information density and whitespace character;
- primary reading order;
- the qualities the user approved and any rejected tendencies.

Separate reusable typography, palette, photographic finish and graphic vocabulary from sample-specific title position, area balance and reading order. The latter remain local unless the user explicitly locks them globally. Do not duplicate the exact sample structure on every image.

## Allowed design devices

Choose scene negative space or an intentional graphic composition according to the selling point. Color bands, shaped divisions, local gradients, detail frames, magnification, semantic icons, accurate connectors and controlled overlap may establish focus, grouping and campaign character. Explain their purpose and inspect the result. Follow visual-expression.md; no device or room-plus-text arrangement is a universal default.

## Pre-submission learning check

Compare the finished image and contact sheet against the supplied competitor set for expression quality, not resemblance. The result should not be materially weaker in:

- immediate selling-point comprehension;
- product prominence;
- informational value of multiple images and close-ups;
- reading order;
- integration of copy with imagery;
- thumbnail impact;
- variety and unity across the set.

If it is weaker, revise internally before showing the user.

Inspect at three reading scales: full-resolution for product and copy accuracy, marketplace thumbnail size for immediate hierarchy and selling-point comprehension, and mobile-screen size for legibility, background interference, and detail density.

For PC-to-mobile transformation, preserve content purpose rather than coordinates.
Use the library's patterns to decide when to stack, retain a simple comparison,
promote one detail, or recompose a widescreen scene. If cropping removes the only
distinguishing product state, mobile must use another supported view or a new
composition.


---

## 主图与详情页合规红线

### 电商主图详情页与虚拟模特棚拍专项融合版 · 进阶技法、避坑红线与跨平台参数映射

> `← 返回主入口 SKILL.md`｜本专册无损保留原主文档 `## ⑤`、`## ⑥` 全部进阶技法、合规红线、高频翻车定点修复表、终检十条及可选跨平台参数映射附录。

## ⑤ 垂类独有进阶技法

1. **「先粗后精」3×3 九宫格多机位生产线**：不要直接生成 9 张高清（成本高且光线/身份必漂）→ 输入 `产品标准四视角 + 模特定妆图 + 真实比例图` 生成 **1 张含 9 格固定机位表的 `3×3` 九宫格**（共享同一套顶主光+侧补光+色温）→ 验收无重复机位后**精确裁切逐格放大高清化**（重绘幅度压至 `0.35` 左右，防带入邻格或跑偏）。
2. **配饰防穿模铁律（帽子/发饰实战验证根治法）**：穿模根因不在具体发型而在**“束发”**（丸子头/马尾/盘发/麻花辫体积必撞帽体后上缘）。**根治手段 = 默认全用「散发」**（披肩直发/微卷/内扣/侧分，颅顶蓬松哑光无刘海，发丝几何上全位于翻边下缘以下）；**同款（含多色同款）发型四维（长度/颜色/造型/分发）必须完全锁死**；少女感 ≠ 童装化（甜感元素每张最多 1 处，禁双辫+大蝴蝶结+厚蕾丝堆叠）；多色同款主款走全流程，少数颜色仅出 1 张**与首图完全同构只换色**，若变浅色须提一档“宁欠勿曝”防高光溢出。
3. **场景族「风格基因级统一，地点级受控随机」**：彻底摆脱“全套同一背景雷同呆板”与“同风格自由发挥失控漂移”。通过 8 层反推提取 `5色彩HEX/6光影/7质感/8氛围` 为全套不可改的基因锁，丢弃原主体与服装，扩展为 **1 主场景 S0 + 3–5 个不同地点子场景**（各绑定专属机位与摄影五要素），同套图轮换不重复地点。
4. **「首帧-视频同体系锁」**：视频首帧的视角、构图、布光就是全片物理事实——想做真人感/UGC 带货视频必须先拍 **`9:16` 镜前持机手机质感 UGC 首帧**（仅继承色彩+氛围，不继承精修大片质感）；大片/街拍视频沿用 KV 系首帧。禁止用棚拍精修大片首帧硬配“手机抓拍”文字。
5. **16 屏复杂结构「两阶段串行拆分」与局部迭代防回退**：涉及分解特写（如运动鞋无鞋面纯发泡中底）时，先单独生成纯净局部中间资产并确认，再引用它排版整屏。后续修改严禁泛泛重出，提示词开头必写**「本轮唯一要改的一处，为最高优先；其余全部按上一版定稿锁死，绝不得回退」**。
6. **大件家具「布光+陈设」物理保真技巧**：布艺沙发每屏必加「色调明亮，禁止画面发黄偏暗」；无独立靠包产品**全屏禁提抱枕/靠包**（否则模型必自动塞满靠枕）；多图叠加一旦出现产品结构混淆，立即降级为**唯一主锚策略**；产品图若是站姿模特合成坐姿大件（如按摩椅），手部先验会压过局部锚点——提前改用坐姿/半躺底图，一次通过率远高于多轮局部修手。
7. **跨境阿语 RTL 与品类风险标签路由**：多图详情页遇到阿语市场须走 RTL 排版复核与单位/数字混排校验；品类同时命中多路由时按**风险成本优先**排序：`硬核动力/燃气/机械安全 > 小家电供电续航 > 户外折叠落地 > 安装适配结构 > 审美生活方式`；叠加风险标签（强参数/高温明火/电池续航/食品接触/儿童/动物/尺寸适配）强制增加专项审查。
8. **局部 vs 全局红线与「发作点补丁」**：主图写作遵循“删掉只影响一处→局部紧贴对象写；影响整张→全局只在第 6 段写”。唯独**放大镜、盾牌、二维码、印章、标注引线、零添加徽章**这类「外壳可生成、内容不可生成」的伪资质高危元素，允许在【画面】/【文字】就近复述一次，并在【红线】标注“发作点已就近复述”。

---

## ⑥ 避坑红线与常见反例自检表

### 6.1 八类表达红线与伪资质边界

- **《广告法》与平台八类禁区**：① **绝对化用语**（最好/第一/顶级/极致/国家级/100%/零差评/永久）；② **虚假承诺**（保证/包治/无效退款/终身/假一赔十）；③ **医疗与保健功效**（治疗/祛斑/美白/防脱/瘦身/抑菌/排毒——只写清洁/覆盖/贴合等物理动作）；④ **销量与排名**（销冠/断货王/TOP1）；⑤ **未确认价格促销**（全网最低/仅此一天/秒杀/爆款/包邮）；⑥ **对比贬损**（碾压/完胜/替代某品牌——只做本品前后同机位对比）；⑦ **资质与认证**（国家认证/权威检测/专利认证——无凭证移入待确认项）；⑧ **虚构体验**（亲测/用了半个月/真实买家/家人都在用）。
- **伪资质边界（极易误判）**：放大镜/盾牌/二维码/红章/“检测报告”字样若出现虚构报告编号或机构名即构成**伪资质法律责任**；放大镜仅可作纯图形，镜片内只放包装上本来存在的 `≤6` 字短语（如“净含量”）。
- **道具与工艺虚假暗示**：配料表无番茄/迷迭香则禁摆；无证据禁出现柴火、土灶、老作坊、手工揉捏、陶罐炖煮（改为中性白瓷盘/蒸锅/办公桌/露营桌）。

### 6.2 高频翻车诊断与定点修复表

| 编号 | 常见反例 / 翻车症状 | 根因 | 定点修复处方 |
|---|---|---|---|
| **E1** | 生成的无人空景里总莫名站着人或残留水印 | 引用了含人物/水印的参考图，像素权重压过否定词 | 空景锚点改**零图片纯文字生成**；带水印图禁作首帧 |
| **E2** | 主图汉字乱码、成对字左右颠倒（如“盐减”） | 未锁位序、字数超 40、或反复重试同手法 | 锁定左右位序且声明不可拆分词组；第 2 次乱码即切**模式②全留白后期贴字** |
| **E3** | 产品越出越像“相似款”或按键/Logo 变形 | 中途脱钩仅靠文字重描产品外观 | 每屏/每张强制挂产品标准四视角图；删掉多余外观形容词 |
| **E4** | 人物在产品旁变成“小人国”或产品巨物化 | 只靠文字写“大小合适”，缺比例参照 | 补挂**真实比例参考图**，大件写入 `宽×高` 比值与占比百分比 |
| **E5** | 帽子/发饰图出现头发反复穿帽体、压帽沿 | 使用丸子头/马尾/盘发/编发等束发造型 | **全改「散发」**（位于帽体翻边下缘以下），且同款全色统一发型 |
| **E6** | 按摩椅/沙发合成模特后双手总搭扶手面上 | 输入模特为站姿垂手图，先验压过凹槽锚点 | 改用**坐姿/半躺**模特图；裁手部放大单独修 1 次，漂移即重开 |
| **E7** | 沙发细节屏凭空多出抱枕、画面偏黄偏暗 | 未写净面约束或漏写布艺防偏色句 | 无靠包产品全屏禁提抱枕；布艺必加「色调明亮，禁发黄偏暗」 |
| **E8** | 海报参考图换景把竞品 Logo/文案/原家具带入 | 泛写“不带入杂物”压不住强海报视觉 | 改用**海报四项声明 + 点名排除清单**（品牌标/中文文案/原产品/原模特） |
| **E9** | 虚构模特千篇一律“AI 网红平均脸”、像蜡像 | 用了 beautiful/cute/flawless/glowing 等评价词 | 删光评价词，改 2–3 个具体解剖不对称钩子 + 反平均脸句 + 毛孔掠射光 |
| **E10** | 16 屏详情页底部漏白边、边框内嵌缩小画面 | 未声明满幅出血，模型自动套海报衬底 | 强制加「满幅出血 full bleed，背景延伸至四边顶满，禁白边/纸边/内嵌框」 |
| **E11** | 联系表生成出 `1:2` 瘦长废图而非 `9:16` | 把总画布 `1:1` 误当作内部单格比例 | 总画布与单格比例分开核算，`4×2` 八格优先选 `9:8` 或 `5:4` |
| **E12** | 上游锚点迭代后多镜批量返工报废 | 锚点未定稿就提前批量创建全部下游任务 | **先跑最难的 1 屏/1 镜做最小验证**；上游换版则全部下游标废重建 |

### 6.3 交付前双模式终检十条

1. 产品轮廓/按键/接口/Logo/包装原印刷字是否与官方实拍图 100% 一致无重绘？
2. 是否已完成模式判定（①完整版 / ②纯净商品），模式②是否已附「后期贴字清单 + 法律责任声明」？
3. 护肤/健康/母婴类是否输出三张宣称清单，全部数字均带唯一上标编号与底部完整脚注？
4. 所有道具/场景元素/鲜活水珠/热气是否有真实凭证，无工艺虚假暗示？
5. 模特年龄 `≥20` 岁、具辨识度钩子、无网红评价词，配饰类统一散发且同款发型一致？
