# 布光情绪路由、病毒传播打分与生图避坑清单


---

## 去塑料感工艺与避坑

### 实操技法速查、去塑料感材质模块与反例自检专册

> 隶属 `06_AI生图与电影美学去塑料感_终极融合版`（v2.1-adapted 无损拆分专册）。主入口见 ``../../SKILL.md``。

## ⑤ 实操技法速查与进阶规则

### 5.1 Story Moment 思维、Attention 指向与构图三档分流
- **Attention 落点即故事**：看远方=等待｜看天空=向往｜看手中物=回忆｜看另一人=对峙/关系｜看地面=失落/沉思｜闭眼=承受｜**直看镜头=写真（电影静帧严禁）**。
- **Visual Hook 三眼序列**：第一眼（最亮/最独特形状，即主体注意对象）→ 第二眼（人物姿态）→ 第三眼（空间环境与情绪）。
- **构图词三档分流**：
  - 档 A 静态可用：`对称 / 单点透视 / 框中框 / 隔玻璃 / 镜面反射 / 负空间 / 低角度仰拍 / 大气透视`。
  - 档 B 降级运动痕迹：`步印慢门拖影（边缘模糊、中央主体清晰）` / `轻微手持边缘柔化`。
  - 档 C **绝对禁用**：`dolly / zoom / pan / tracking / crane / whip / 推轨 / 摇镜 / 跟拍 / 环绕 / 升格`。

### 5.2 反 CG 去塑料感「防油律」与 12 类按需材质模块
> **诊断「油」的 6 个信号**：① 蜡光额头/鼻尖规则圆高光/零毛孔中断；② 全画面均匀锐利零颗粒；③ 青橙双色死勾边；④ 衣褶像展示模太整齐无使用感；⑤ 接触阴影太干净飘浮；⑥ 无身份的精致网红感。**处方 = 真实材质响应 + 符合身份（≠盲目脏旧化）**。

| 场景材质（按需挂载，绝不叠满） | 核心英文物理描述（可直插第四段 / Material-Light 层） |
| :--- | :--- |
| 人脸/肖像 | `natural facial planes, matte skin with soft specular highlights, subtle pores and peach fuzz only where visible, clean eye highlights, no waxy gloss` |
| 布料/服装 | `geometry-aware weave or knit structure, fibers following folds, grazing light revealing raised texture, no flat printed texture` |
| 金属/武器/机械 | `roughness variation, worn edges catching narrow anisotropic highlights, oxidized matte flats absorbing light, no uniform chrome gloss` |
| 毛皮/鳞片 | `fur grouped into readable strands, matte response, no plastic sheen` / `scale edges catching grazing light` |
| 玻璃/水/光面 | `strict reflection boundaries, distance- and roughness-correct reflections, no milky global mirror floor` |
| 石材/陶瓷/建筑 | `matte porous response, chipped worn edges only where exposed, contact shadows in seams, no random dirty speckle` |
| 湿街/雨夜 | `strict dry/wet boundaries, dry asphalt dark and absorbing, shallow puddles carrying controlled specular reflections, no global wetness` |
| 暗部/黑背景 | `smooth dark tones, readable shadow floor, clean value separation, low texture background, controlled rim light` |
| 雾/薄雾 | `layered depth through fog (thin near camera, wall-like in distance), motivated diffuse light, no flat white fog wall` |
| 水墨/油画/NPR | `intentional brush edges, clean negative space, controlled pigment texture, readable silhouette, no muddy buildup` |
| 产品/海报 | `clean silhouette, protected logo/text area, polished spacing, smooth gradients, detail only on hero surface` |
| 载具/硬表面 | `matte and satin panels separated by roughness width, worn edges only at contact points, dust trapped in seams only` |

### 5.3 19 组风险词替换表（写完必扫）

| ❌ 删掉的高风险/噪音词 | ✅ 替换为物理可执行描述 |
| :--- | :--- |
| `ultra detailed / hyper detailed / 8K` | `balanced detail` / `selective fine detail` |
| `micro detail everywhere` | `detail concentrated only on meaningful surfaces` |
| `wet glossy / glossy reflective` | `strict wet/dry boundaries` / `roughness-correct reflections` |
| `cinematic bokeh background` | `clean blurred background` |
| `dark atmospheric background` | `smooth dark tones with low texture background` |
| `beautiful lighting` | `motivated key light, controlled bounce, protected highlight texture` |
| `realistic texture / textured` | `physically distinct material response with natural texture only` |
| `no blur / no clutter / no extra people` | `sharp hero silhouette` / `clean negative space` / `single clearly framed subject` |
| `no dirty face marks` | `clean natural skin planes, subtle pores only where visible` |
| `no old blue-purple shadow glow` | `neutral shadow color with controlled cool rim light only on edges` |
| `no text everywhere` | `plain background with protected blank areas` |
| `cinematic`（裸词） | 真配方：具名光学 + 时段 + 色板 grade + DP 参考行 |

### 5.4 光影特征物理转写 & 光学效果节制律
- **色卡光影→物理句**：如 `低调+单硬侧光`→「仅一盏硬质侧光自左侧 45° 打入，受光面窄、背光面深、阴影边缘硬朗」；`对比比 >80%`=硬光锐影，`<50%`=低对比漫射柔光。`55% warm + 45% cool` 指定暖落实用光与肤色、冷落天空与远景阴影。
- **光学效果节制律（每张最多「1 主光学 + 1 轻辅效果」）**：焦散（树叶/水/玻璃）、局部柔光溢出（发丝/白布）、轻微边缘色散（红青/蓝紫，**仅作用于前景与外围边缘，严禁覆盖瞳孔鼻梁嘴唇**）、旋焦（仅用于外围散景，**禁用于建筑直线场景**）。**铁律：先有真实阳光与硬影，再有局部柔光与溢出；高光绝不铺满面部皮肤。**

### 5.5 生命感人像 MODE A/B/C 与强脱敏机制
- **MODE A（普通照片升级）**：锁脸、锁姿态、锁年龄服装，仅做肤色校正/去临时瑕疵/发丝整理，禁明星化网红化。
- **MODE C（氛围感大片升级）**：保留原人物原事件，重点重构光比把人「捞出来」、拉景深、换色温关系与背景光斑。
- **MODE B（原创电影人像）**：景别配比 `50%近距离特写(24–35mm) + 30%中近景(带手部动作) + 15%非常规中景 + 5%大景小人`；高饱和高对比但面部**必须柔润哑光清透**，视觉冲击由水花、前景、焦散与光色承担，不由油光假脸承担。

### 5.6 负面卫生层 6 条纪律（全平台共享）
1. **先正向锁，后写避免**：能用正向材质描述解决的绝不靠负面。
2. **只装广谱失效类**：伪影、畸形、风格漂移、水印、塑料假材质。
3. **禁当旧失败记忆库**：绝不把上一次偶然跑崩的特定物件/颜色写进负向（会反向召唤它）。
4. **四拳制（MJ `--no`，总 8–14 词）**：风格拳（`CGI, 3D render, game screenshot, illustration, anime, plastic texture`）+ 时代拳（按世界观）+ 水印拳（`text, letters, logo, watermark`）+ 场景死亡点（2–4 个）。
5. **GPT 安全窄块（7 项）**：`Avoid: ghost texture, latent artifacts, hidden watermark-like marks, repeated micro-pattern noise, muddy shadows, noisy bokeh, pasted-on texture.`
6. **平台转化**：写给 MJ 放在 `--no`；写给 GPT/香蕉系改为紧凑 Avoid 行或直接转正向约束。

### 5.7 MJ 官网长度预算压缩四刀（超 900 中 / 1900 英必砍）
1. **删形容词留名词与数字**（「刺眼白光」→「白灯口」；「约一米八」→「1.8m」）。
2. **同类句合并**（五层光一句串联，环境清单用顿号压缩）。
3. **负向砍到 8–10 词**（保风格 2 + 水印 3 + 场景死亡点 3–5）。
4. **色板外包给 `--sref`**（正文只留 1 句光色关系）。

---

## ⑥ 避坑红线与常见错误反例自检表

| # | 高频翻车点 | ❌ 错误反例 | ✅ 正确改法 |
| :---: | :--- | :--- | :--- |
| 1 | 堆质量布尔词 | `8K, ultra detailed, hyper realistic, HDR, masterpiece` | 替换为 `balanced detail` + 具体材质响应 + 胶片颗粒与实拍锚 |
| 2 | 静态图写运镜 | `dolly in slowly, camera panning right, crane up` | 删运镜词；改固定物理机位或「画框边缘步印拖影，主体清晰」 |
| 3 | 夜戏套高调收束句 | 低调夜戏里写「整体明亮、空气通透」 | 改「暗部压六成、仅一处窄暖高光、暗部有层次不死黑」 |
| 4 | 情绪与色系撕裂 | epic 史诗巨构配糖果浪漫柔光；solitary 配高饱和 | 按 4.6 交叉表纠偏：epic 配大地暖/冷史诗；solitary 配极简冷构 |
| 5 | 只列色名不闭环 | 「画面使用红色、蓝色、金色」 | 「主色深青 #1F3A4D 占50%，辅色暖琥珀 #C98A4B 占20%，点缀 #FFD166 占5%，其余25%交窗外月光」 |
| 6 | 人物「拍状态」 | 「一个少女拿着剑站在竹林里」 | 「成年女侠刚刚停下脚步，举剑至胸前，视线落在前方林荫」 |
| 7 | 塑料油腻网红脸 | 额头整片亮带、无毛孔磨皮、浓妆大双眼皮 | `matte skin, subtle visible pores, broken asymmetric highlights` |
| 8 | 乱用无效/停用 MJ 参数 | `--v 8.0 --hd --preview --q 2 --s 750` | 官网正统：`--v 8.2 --style raw --s 100`（按需 `--sref/--oref`） |
| 9 | 字符超限拒出 | 中文写 1,400 字直接贴 MJ 官网 | 严格压缩至 **中文 ≤900 / 英文 ≤1900**，长版存 GPT 稳固站 |
| 10 | 英文段混入中文 | `Photoreal scene，「不要文字」 --ar 21:9` | 英文版零中文零中文标点，单段直贴 |
| 11 | 偷挂个性化 P 值或伪 URL | 未授权自动加 `--p ...` 或 `--sref /local/path.png` | 仅显式要求加 `--p`；无公网 URL 绝不写假 `--sref` |
| 12 | 脏图打补丁式修复 | 「帮我去掉上一张图的脏噪点和塑料感」 | 用 Clean-Slate 模板重新构建物理材质与光照层 |

---


---

## 情绪色彩路由与病毒打分标准

### 情绪反推表、导演首选备选对比、单轴混搭安全法与 15 条避坑反例专册

> 隶属 `10_导演风格与垂直美学词典_终极融合版`（v2.1-adapted 无损拆分专册）。主入口见 ``../../SKILL.md``。

## ⑤ 实操技法速查与进阶融合规则

### 1. 情绪 → 电影视觉决策反推表（先定观众感受，再挑参数）

| 情绪目标 | 机位角度 | 焦段 | 构图 / 景深 | 光线 | 主色倾向 |
|---|---|---|---|---|---|
| 恐惧 / 压迫 | 仰角 / 极低机位 | 广角 14–24mm | 主体被框压截顶 / 浅景深虚威胁 | 逆光/顶光/单侧硬光 | 冷蓝 / 脏绿 / 去饱和 |
| 巨大尺度 | 极低机位 / 高位俯瞰 | 超广 12–16mm | 人物极小环境主导 / 深景深 | 漫射天光 / 黄金侧光 | 暖橙 + 冷蓝对比 |
| 敬畏 / 神话 | 仰角 / 低机位 | 广角+长焦压缩 | 垂直线主导居中 / 中景深 | 丁达尔光 / 逆光晕 | 金色 / 琥珀 / 神圣白 |
| 幽闭 / 无路 | 平视 / 微仰 | 24–35mm | 四面封堵无消失点（删天/路/门/窗）/ 浅景深 | 低调单点光 | 深棕 / 黑绿 / 暗红 |
| 孤独 / 遗弃 | 俯角 / 远景 | 85–135mm | 主体极小大负空间 / 深景深 | 平光 / 阴天漫射 | 冷灰 / 褪色蓝 / 脏白 |
| 权力 / 权威 | 仰角 | 24mm | 主体占上方压低观众 / 中景深 | 顶光 / 强侧光 | 高对比黑白 / 深蓝 |
| 追逐 / 恐慌 | 手持晃动 / 低机位 | 24–35mm | 偏移不稳 / 浅景深 | 混乱闪烁光 | 去饱和 + 高对比 |
| 亲密 / 脆弱 | 平视 / 微俯 | 85–135mm | 居中背景虚化 / 极浅景深 | 柔光 / 侧逆光 | 暖肤色 / 低饱和暖调 |
| 冷感 / 无生命 | 平视 / 俯角 | 50mm | 对称几何 / 深景深 | 均匀冷光 / 荧光 | 冷白 / 蓝灰 / 无菌绿 |
| 灾难纪实 | 手持 / 肩扛 | 24–35mm | 不完美偶尔出框 / 中景深 | 现场自然光 | 去饱和真实色温 |

### 2. 常见题材「首选 vs 备选」导演四轴对比速查

> 未指定导演时按场景目标给出 2–3 个候选，**说明四轴差异后单选加载，绝不平均混合**。

| 场景目标 | 首选导演 | 备选导演 | 核心四轴差异 |
|---|---|---|---|
| 都市孤独 | 王家卫 | 蔡明亮（偏固定死光空镜） | 反射杂光压缩与残缺相遇 vs 固定死光与空旷日常疏离 |
| 家庭关系 | 是枝裕和（温润自然日常） | 小津安二郎（低机位固定留白） | 灵活室内自然光与交叠关怀 vs 固定低视角与空镜余韵 |
| 犯罪侦查 | 大卫·芬奇 | 刁亦男（公区杂光宿命） | 低照度中性信息链聚焦 vs 公共实用光池里的尴尬危险 |
| 暴雨自然压迫 | 黑泽明 | 阿方索·卡隆（连续路线） | 强天气反差与多面冲突调度 vs 移动长镜头下自然曝光过渡 |
| 青春与记忆 | 岩井俊二 | 毕赣 | 高调冷白逆光与脆弱定格余象 vs 潮湿光晕与可走动时空迷宫 |
| 制度与权力空间 | 斯坦利·库布里克 | 丹尼斯·维伦纽瓦 | 形式秩序与被规训的个体动作 vs 广袤暗重压迫与极小人物 |
| 科幻宏大尺度 | 丹尼斯·维伦纽瓦 | 克里斯托弗·诺兰（机制紧迫） | 沉重沉默空间吞没个体 vs 实景机械结构与交错行动路线 |
| 历史史诗 | 张艺谋 | 胡金铨 | 集中色块矩阵与仪式队列 vs 门槛可读光影与古典图形留白 |
| 梦境与心理异常 | 大卫·林奇（现实接缝） | 毕赣 | 情绪化实用光池与因果断裂 vs 潮湿步行连续与时间迷失 |
| 动作调度 | 胡金铨 | 黑泽明 | 清晰门槛与舞台化定势间距 vs 风雨材质力量与多平面碰撞 |
| 荒诞喜剧 | 韦斯·安德森 | 奉俊昊（阶级空间反转） | 手工正交秩序里的别扭小动作 vs 社会阶层色区与地位翻转 |
| 现代疏离建筑 | 杨德昌（窗廊关系映射） | 丹尼斯·维伦纽瓦 | 日常实用光下的清晰中景关系 vs 压抑巨物负空间矮化个人 |

### 3. 正交叠加规则与「单轴混搭」安全法
- **四层正交叠加**：`内容剧本层（事件/情绪） × 导演四轴层（本词典④A） × 材质/胶片层（④B/④E） × 景别/运镜/声景层`。换风格只换第 2–3 层，不动人物身份与台词逻辑。
- **双导演合法混搭铁律**：**禁止对半平均指纹！** 第一导演占据核心戏剧、光源与构图（主权 80%）；第二导演**只准借 1 个兼容轴**并写明（如「以芬奇程序性信息链为主，仅借毕赣局部实景灯晕开」）。
- **典型高危混搭黑名单**：
  - 黑泽明「天气乱流多向碰撞」 × 张艺谋「仪式化色块队列」→ 互相抵消张力；
  - 韦斯·安德森「柔和均匀正交手工感」 × 库布里克「冷酷高控制度威压」→ 喜剧与压迫失焦；
  - 岩井俊二「冷白高调逆光」 × 胡金铨「金色芦苇琥珀染色」→ 光色互吞；
  - 王家卫「主观反射遮挡拖影」 × 蔡明亮「固定死光空旷疏离」→ 剪辑心理矛盾；
  - 东方巨物「清透数字无颗粒」 × 暗房阳光「强柔焦浓颗粒」→ 巨物清晰尺度被糊掉。

---

## ⑥ 避坑红线与常见错误反例自检表

| 编号 | 常见错误反例（❌） | 正确写法 / 修复（✅） |
|---|---|---|
| 1 | `电影感，高级感，大师级摄影，8K，超清，HDR` | 删除布尔噪音词，改写为 `ARRI Alexa 35 / Vision3 500T + 4:1 光比 + 侧45°主光 + 阴偏青暖高光` |
| 2 | `王家卫风格：旗袍、抽烟、满屏霓虹灯滤镜` | 改为真实杂光混打、门框/玻璃反射遮挡、未完成的私密动作与选择性拖影 |
| 3 | `胡金铨武侠，现代高锐度毛孔特写 + 战术皮革护腕 + 青橙调色` | 改为 1970–80s 旧彩球面柔焦、干净纯色宽袖长袍、暖象牙面补光 + 单一强色域 |
| 4 | `岩井俊二纯爱，暖黄金色夕阳逆光，复古做旧褪色照片` | 严禁金黄做旧；改冷白银强逆光发丝透光、`2000s DV + 35mm` 浓郁清透、暗部不死黑 |
| 5 | `冷调连环凶案，鲜红血泊 + 幽绿鬼火 + 悲壮交响 BGM` | 暗红 `#5C1010` 禁鲜红与鬼色；禁 BGM，改 `30–60Hz 底噪 + 1–2s 静默 + 钟表滴答` |
| 6 | `犯罪类型复古胶片 = 整体低饱和、阴郁灰褐、暗黄旧图` | 改浓色胶片响应：20%–50% 中高密度主场色 + 浓密受邻色微染的近黑 + 饱满肤色 |
| 7 | `手机自拍 Vlog：女主独自走街，5 米外稳定轨道环绕全身` | 违背自拍物理逻辑；改前置手持 `0.4–0.7m` 或已放好的临时固定机位 |
| 8 | `簪花女郎裸背处直接铺满珍珠花卉刺绣` | 刺绣必落于前胸织锦上（防被识别成皮肤刺青），负向加 `tattoo-look embroidery-on-bare-skin` |
| 9 | `韦斯·安德森构图写“严格中轴对称”却出现竖墙缝切开人脸` | 加写「中轴由左右布景暗示不画实体中线，人物脸部前方无任何竖线/门缝切割」 |
| 10 | `实拍提取结果里写“穿红裙女孩低头不要模糊”` | 剔除主体/服装/动作与否定词，只输出纯光学与影调参数，干净程度用正向词表达 |
| 11 | `3D 国漫 / 二次元 prompt 混入毛孔细节与排除 CG 渲染感` | 严守 R/C/D 材质族隔离，C/D 族禁写真实肤质正向段，也禁排 CG 渲染感 |
| 12 | `给 1970s 电影帧做 4K 修复时去颗粒磨皮并猜出糊掉的店招字` | 保留原生胶片颗粒与暗部纹理；看不清的文字保持原状或标不可确认，严禁猜字 |
| 13 | `东方巨物没写尺寸比例，只写“极其巨大的莲花”且冒出大莲蓬` | 写明直径/画面占比/人物比例/参照物，并明确平坦细密花蕊（禁无依据 `lotus pod`） |
| 14 | `提示词里留 “35mm 或 50mm / 偏左或偏右 / 暖光 or 冷光”` | 交付前清空全部未决选项，全部落成单一确定物理描述 |
| 15 | `静帧提示词夹带 dolly/pan/zoom，或中文段夹 --ar --no` | 静帧只写机位位置与动态模糊痕迹；MJ 参数统一挂英文句末 |

---
