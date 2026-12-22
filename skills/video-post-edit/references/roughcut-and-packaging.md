# 口播粗剪精剪、单行字幕、花字与画中画包装规范


---

## 口播精剪与视听包装规格

### 后期剪辑端到端工作流与核心参数模板专册（含 EDL / `本地剪辑工程` v1）

> 隶属 `08_后期剪辑与音画包装_终极融合版`（v2.1-adapted 无损拆分专册）。所有剪辑脚本与 HTML/字幕模板已整合至唯一套件 **`examples/剪辑工程套件/`**。

## ③ 标准化端到端工作流（分步骤 + 门禁检查）

### Step 0 · 架构与模式路由（先理清三代手册与两种交付）

| 维度 | 选型 A | 选型 B | 选型 C |
| --- | --- | --- | --- |
| **剪辑内核** | **`本地剪辑工程` v1（新版主力）** | **`本地剪辑脚本` 常规版（兼容主力）** | **`edit.json` + `edl.py`（声明式 EDL 抢救资产）** |
| **适用场景** | 双向对接可视化时间线剪辑器、独立调色轨、透明叠层、局部范围粗剪、云端渲染 | 通用 FFmpeg/Python/HyperFrames 批处理、离线合成、脚本驱动复杂动效 | 需跨工具留存**人类与面板可改 JSON 工程**、支持参数化模板 `window.__params` 反复重出 |
| **交付开关** | 默认「渲染成片」；若要求只改工程则走「仅更新时间线」（跳过渲染） | 轻量确定性任务直出；复杂任务建 `project.md` 分步中间文件 | `check` 1s 校验 → `render` 出片 + 生成 `.receipt.json` 指纹 |

**口播包装双模式开关**：
- **一步直出模式**（源自原版 v8）：素材齐备且用户授权一次出片 → 粗剪 + 字幕/花字 + 小窗一次写入并渲染。
- **两段式确认闸模式**（源自精简版 v1，**推荐默认**）：① 仅写 `clips` 出无包装粗剪片 + 删除清单 → ⏸ 等用户确认 → ② **原样沿用已确认 `clips`** 一次写全字幕/花字/小窗/音效。**严禁把粗剪成片当新素材再剪**（二次转码且时间映射全乱）。

> **给剪辑子代理写 Brief 准则**：原话照抄用户的明确要求（时间点/版式/比例/要保住什么）；补充剪辑师看不到的上下文（节点含义/上一版哪不满意）；**不要塞入**用户没提的裁切/加边/模糊底/像素换算/缺省规则——写进去反而会锁死变通。

### Step 1 · 事实采集与素材盘点（首轮并发）
- 一次并发完成：读取素材元数据（时长/fps/画幅/编码）、`look` 概览硬切边界与构图/已有烧录字、获取词级转写（语音任务）、标注每条素材属性（口播底片 / 非口播证据 / 装饰 B-roll / BGM / SFX）与派生关系（`derived_from` 尾帧续写段必查接缝）。
- **门禁 G1**：精确切入点必须用 `0.1–0.2s` 细粒度抽帧/客观硬切点或词级时间戳锁界，**禁止凭概览图格距心算**；含数字人/参考口播时，先核验帧率（Seedance 2.0 参考视频需 `≤30 FPS`）。

### Step 2 · 粗剪净化 / AI 分镜优化
- **口播粗剪**：执行「删四类（超阈值静音/口水词/废话镜/冗余重复）+ 留两种（刻意强调/呼应回扣）」；**同时在此步完成超长句语义断句**（根治字幕双行唯一节点！）。
- **AI 分镜一键优化（三项必检，绝不跳步）**：
  1. **镜头顺序**：多镜片段逐镜写明「谁在做什么状态」，检查因果/问答/动作先后倒置并重排。
  2. **节奏**：逐处判断静帧/静音/说完空等是「空转」还是「表演余韵」（反应/情绪未落），仅收紧空转。
  3. **接缝**：检查动作状态不倒退、表情不无缘由突变、**同一主体相似画面不出现两次**（先裁重复而非拿转场遮盖）；明显换景别/机位正常硬切；同录音不同机位**不要删掉一个机位**，改交替剪。
- **门禁 G2**：输出硬检无 `WORD_SLICED`（<0.08s 切词）和 `MICRO_CLIP`（<0.4s 极短碎片）；核对 `deleted_utterances` 无误删关键台词；局部粗剪锁定片段逐 ID 未动。

### Step 3 · 预处理与画幅/调色/去字幕（按需）
- **改画幅**：只用裁切+等比缩放铺满（禁默认加黑边/模糊底/拉伸变形）；按镜头主体动态取景（口播看脸、产品看手、录屏看操作区）。
- **去烧录字幕/水印**：**先擦除再加新字幕/花字**；整片传原片勿窄条裁剪提交；带字图标一起框选一次提交，残留纯图形 logo 用 `delogo` 局部糊掉；满屏斜排淡水印如实报不可靠。
- **调色轨**：全局定调/跨镜头统一/HSL 微调/暗角/颗粒/锐化一律走**独立调色轨**（`FormulaVersion=1`）+ 毫秒级 `grade-preview` 量化对齐 `luma` 与 `R-B`；仅局部蒙版/降噪/去雾回退离线预处理。

### Step 4 · 视觉包装（画中画 / B-roll / 花字 / 字在人后 / 动效）
- 按模块 ④ 规则挂载：B-roll（2.5–5s 穿插，留开头 ≥1.5s 露脸与结尾收束）、PIP 人物小窗（三道闸）、花字/人名条/片头（优先用单层 `paint-order: stroke fill` + 静态内联 DOM）、可选「字在人后」抠像叠字。
- **门禁 G3**：写回前本地 1–2s 预览叠层关键时刻 + 入点 `[t_in-0.1, t_in+0.05]` 双帧，检查无压脸、无压原字幕、无出框、无动画中途撞车、无 GSAP 报错。

### Step 5 · 字幕与音画混音
- **字幕永远最后一步（且在最顶层不被图层遮住）**：先用转写/校对原文对齐成片时间（`subs make` 或原生 `.lt-caption`），单行预算严格达标；仅在花字占屏与片尾 CTA 窗口设 `hidden: true`。
- **混音规范**：人声对白拉平（目标参考流媒体 `-14 LUFS` / EDL `-16 LUFS`）；花字 SFX 与花字同帧触发（**`decibel: -3` 铁律**）；BGM 在人声处压低（口播 `-20dB` 以下，图播 `-18~-20dB`，讲解 `-22dB` 以下），首尾淡入淡出。强节奏卡点片切点误差控制在 **`≤ 3 帧`**，交付**「带 BGM + 无 BGM（保留 SFX）」双版**便于二次配乐。

### Step 6 · 终检与交付说明
- 核对：时长/分辨率/帧率/黑场/响度/逐句人声响度/音画同步（`av-sync`）+ `look` 抽看成片关键时刻与接缝 + `listen` 验听切点爆音与混音。
- 交付必附：① 改动清单与依据（删了什么/占比/为什么）② 字体双位声明 ③ 音效声明 ④ 未用素材及原因 ⑤ 已知限制（如抠像发丝、水印残留、改画幅裁掉了什么）。

---

## ④ 可直接复制套用的核心模板与表格

### 表 1：口播粗剪「六种重复、两种必留」与 `cut_mode` 规则

| 重复类型 | 特征 | 处理 | `cut_mode` 与删除占比警戒 |
| --- | --- | --- | --- |
| 同义反复 | 同一主张换说法再说 | 删表达差的那遍（非默认留第一遍！） | 句间删除：**不写**（保底气口） |
| 句子重启 | 说半句停下重说 | 删没说完的半句 | 句间删除：**不写** |
| 兜圈子 | 绕几句才落点 | 删铺垫从落点起 | 句间删除：**不写** |
| 泛泛而谈 | 无信息量（「就很不错」） | 删 | 句间删除：**不写** |
| **刻意强调** | 连续重复加强语气（「真的，真的好用」） | **必留（修辞）** | 句内口水词剔除：**相邻两段均标 `filler`** |
| **呼应回扣** | 片尾复现开头钩子 | **必留（结构）** | 静音阈值全片统一 `0.35–0.5s`（长停顿压到 ~0.3s 呼吸感，禁压零） |

> **删除占比口径**：静音+口水词 `≤35%`（超了回调阈值）；含删重复 `35–50%` 正常；总量 **`>50%`** 必复查是否误删修辞/回扣并在总结说明。留遍优先级：① 表达最完整清楚 → ② 语气最有说服力 → ③ 同等条件取靠前。

### 表 2：口播包装核心参数速查（字幕 / 花字 / 视觉 / 声源 / 抠像）

| 模块 | 硬参数与推荐值 | 避让与限制 |
| --- | --- | --- |
| **单行字幕预算** | 9:16 竖屏：中文 **`≤ 14–16 字`** / 西文 `≤ 28–32 字符`；16:9 横屏：中文 **`≤ 20–24 字`** / 西文 `≤ 40–46 字符` | 禁手动换行双行、禁撑高字幕框；超限先微缩字号，仍超**回粗剪断句**；Regular/Medium 字重 |
| **花字触发表与配色** | 全片 **1 主色 + 1 对比色**（如暖金 `#FFCE3A` 或荧光绿 `#C6FF3D` + 警示红 `#FF4D4D`）；文案 **2–4 字**（≤6 字），**照抄台词原词**；停留 2–3s | 仅打：数字/结果、产品首现、转折对比、痛点否定；总数 `≤ 段落数一半` 且**禁连续两段都打**；Bold/Black 字重 |
| **花字位置 & 字幕让位** | 人物出镜禁 `center`，只用 `left / right / top`（或角落锚定）；PIP 在右上则花字选对侧 `left` | **`hidden: true` 仅限两处**：花字占屏 2–3s、片尾 CTA；**非口播+小窗段落绝对禁藏字幕！** |
| **B-roll 节奏** | 单段满画幅 **2.5–5s**（<2s 闪帧、>6s 忘主角）；相邻留 `≥0.5s` 露脸；开头露脸 `≥1.5s`；≥2s 静图不写 anim 默认 Ken Burns | 产品对照用 `corner`；台词对不上宁可不放；平均每 5–8s 一次视觉变化，禁超过 10s 纯人物无变化 |
| **PIP 画中画（三道闸）** | 闸1 有非口播 → 闸2 强/中相关才挂 → 闸3 **同起同止不许单独硬切、中途不撤**；`corner: top_right`（占用改 `top_left`），禁 `bottom_*` | 形状仅方（`none`）和正圆（`circle`，裁约 21% 易切头）；素材必为**当前时间窗那段口播同偏移** |
| **字在人后（抠像叠字）** | 仅在真实存在带 alpha 人像抠像 WebM 时启用（同窗、对齐 `media_start_sec`、置顶层 `over_text`） | 大字放在人物躯干/脸部部分重叠高度（**35%–45% 画面高**），禁 `top`（实测会被头顶/发饰/帽子吞没） |

### 表 3：花字闭集 SFX 预设与 `decibel: -3` 混音铁律（保留 `#30` 实测资产）

> **全片最多用 2 条音效**（主色花字统一 1 条 + 痛点/否定固定 `swoosh`），与花字起点完全同步，不提前、不循环、不拖尾；**没花字不撒音效，严禁拿音效拉长当 BGM**。

| 文件名 | 听感与绑定场景 | 可选闭集 CDN 参考 URL（导入节点后引用，会话内只导一次） |
| --- | --- | --- |
| `short-whoosh-swipe` | 短促一划最干净｜**默认主色款**：数字/结果/产品首现 | `https://cross-platform-res.liblib.art/upload-images/5ef327e771bd41dd9256289dd7127f5a/5a817bedb04d6efa819ea4a693824ac0c9993a28.mp3` |
| `mouse-click` | 干脆一「嗒」｜2–3 字短花字、工具/3C 主色款 | `https://cross-platform-res.liblib.art/upload-images/5ef327e771bd41dd9256289dd7127f5a/6d550d3f18c8de116a8cd0c73a9abafc382de81f.mp3` |
| `movement-swipe-whoosh` | 划过带位移略长｜前后对比/转折主色款 | `https://cross-platform-res.liblib.art/upload-images/5ef327e771bd41dd9256289dd7127f5a/b3f5c5c29213077dbd9d3eec13506a77b8d69458.mp3` |
| `swoosh` | 呼过声最重｜**对比色痛点/否定**、片头与片尾 CTA | `https://cross-platform-res.liblib.art/upload-images/5ef327e771bd41dd9256289dd7127f5a/b0f9d52e7cc4630d0a00b80bb81ecac7a5a6b917.mp3` |

> **🔊 `decibel: -3` 实测原理（核心踩坑）**：`decibel` 是**绝对衰减**，不是「比人声低多少」。这 4 条素材本身已比口播轻约 `6dB`，设 **`-3`** 后正好落在「听得见但不抢人声」的甜点（合法区间 **`0 ~ -6`**）。若误写 `-18`，会比人声低 **`24dB`**，彻底跌入语音掩蔽阈以下——文件进了成片却**一声都听不见**。

### 模板 4：第二段包装必附「三项声明」+ EDL 剪辑单 (`edit.json`) 标准骨架

```text
【字体声明】（仅两行，写全拼对且声明真实字重，禁跨位混用）
- 字幕位：<完整字体名> | 字重 Regular/Medium | 挑选依据：...
- 花字位：<完整字体名> | 字重 Bold/Black | 挑选依据：...
【音效声明】主色选用 <short-whoosh-swipe / mouse-click / movement-swipe-whoosh>（依据：...）；痛点使用 swoosh（若无注明「无痛点类花字」）。
【未用素材】<素材名>：未对应具体台词 / 画质不符（宁缺毋滥）。
```

```json
{
  "output": "out/成片.mp4",
  "size": "1080x1920", "fps": 30,
  "main": [
    { "id": "m1", "src": "src/a.mp4", "start": 2.42, "end": 6.85 },
    { "id": "m2", "src": "src/b.mp4", "start": 0.0, "end": 3.10, "fit": "cover", "dissolve": 0.3, "volume_db": -3 }
  ],
  "layers": [
    { "id": "pip", "kind": "video", "src": "src/a.mp4", "start": 2.42, "end": 6.42, "at": 0.4, "box": [660, 120, 360, 640], "fit": "cover", "radius": 24 },
    { "id": "title", "kind": "html", "dir": "work/title", "at": 0.0, "params": { "title": "核心结论" } }
  ],
  "audio": [
    { "id": "bgm", "src": "src/bgm.mp3", "at": 0.0, "volume_db": -18, "fade_in": 1.0, "fade_out": 2.0, "duck": true, "loop": true }
  ],
  "subtitles": { "script": "work/lines.txt", "args": ["--align", "bottom"] },
  "loudnorm": true
}
```
> **注**：`edl.py` 独有 `window.__params` 参数化机制——HTML 动效内引 `<script src="params.js"></script>` 读 `window.__params.title`，改字/换色无需碰 HTML；下轮微调只改 `edit.json` 对应项即可复现出片。

### 模板 5：`本地剪辑工程` v1 极简工程与 22 枚举转场 / 调色轨速查

```html
<div id="root" data-composition-id="main" data-lt-version="1" data-width="1920" data-height="1080" data-fps="30" data-duration="10.0">
  <lt-track id="t-main" data-track-type="video" data-track-index="1">
    <video id="c1" data-lt-asset="v-1" data-start="0" data-duration="5.0" data-source-start="0" data-source-end="5.0"></video>
    <video id="c2" data-lt-asset="v-2" data-start="5.0" data-duration="5.0" data-source-start="0" data-source-end="5.0"
           data-lt-transition-in="fade" data-lt-transition-duration="0.5" data-lt-audio-xfade="0.15"></video>
  </lt-track>
  <lt-track id="t-color" data-track-type="color" data-track-index="2" data-lt-color-track="0">
    <lt-color id="cg" data-lt-color-index="0" data-start="0" data-duration="10.0" data-lt-grade-ref="g0"></lt-color>
  </lt-track>
  <lt-track id="t-gfx" data-track-type="graphic" data-track-index="3">
    <div id="t1" class="lt-graphic" data-start="0.2" data-duration="2.5"><span data-cross-platform-text>标题示例</span></div>
  </lt-track>
</div>
<template data-lt="color-grades">{"g0":{"formulaVersion":1,"params":{"exposure":4,"contrast":10,"highlights":-15,"shadows":10,"temperature":12,"tint":0,"saturation":6},"vignette":12,"grain":6,"sharpen":6}}</template>
```
- **22 推荐转场枚举**（写在同轨相邻后一段，时长默认 `0.5s` ≤ 较短邻段一半，**严禁废弃的 `dissolve`**）：
  - 淡化/缩放：`fade`、`fadeblack`、`fadewhite`、`zoomin`
  - 擦除/滑入：`wipeleft`/`wiperight`/`wipeup`/`wipedown`、`slideleft`/`slideright`/`slideup`/`slidedown`
  - 几何/风吹：`vertopen`/`horzopen`、`circleopen`/`circleclose`/`circlecrop`/`rectcrop`、`hlwind`/`hrwind`/`vuwind`/`vdwind`
- **调色轨白名单**：仅 `exposure`/`contrast`/`highlights`/`shadows`/`temperature`/`tint`/`saturation`/`strength`/`hsl`（8 色 `red/orange/yellow/green/cyan/blue/purple/magenta` 各含 `hue/sat/lum`），顶层 `vignette/grain/sharpen`；层数 ≤5/片、≤200 块/工程。禁编造 `brightness/warmth/vibrance/fade` 等键。

### 模板 6：声明式主轨粗剪计划 (`roughcut apply`) & 透明叠层单层描边 CSS 样板

```json
[
  { "id": "clip-1", "asset": "v-aaa", "source_start": 0.40, "source_end": 4.80 },
  { "id": "clip-2", "keep": true },
  { "id": "clip-3", "asset": "v-ccc", "source_start": 0.00, "source_end": 5.20, "audio_xfade": 0.10 }
]
```
```html
<!-- 推荐可编辑单层描边花字（改字不留重影；禁渐变字同时写 text-stroke） -->
<div class="hz" data-cross-platform-text><span>高</span><span>能</span><span>预</span><span>警</span></div>
<style>
  .hz { display: inline-flex; font-size: 96px; font-weight: 900; filter: drop-shadow(0 6px 0 rgba(0,0,0,.45)); }
  .hz span { display: inline-block; color: #ffe347; -webkit-text-stroke: 14px #1a0b00; paint-order: stroke fill; }
</style>
```
```bash
### 离线叠加透明 VP9 WebM（-c:v libvpx-vp9 必放图层 -i 前，否则变黑底！）
ffmpeg -i base.mp4 -c:v libvpx-vp9 -i layer.webm \
  -filter_complex "[1:v]setpts=PTS-STARTPTS+2/TB[l];[0:v][l]overlay=0:0:eof_action=pass,format=yuv420p[v]" \
  -map "[v]" -map 0:a? -c:v libx264 -crf 19 -preset veryfast -c:a copy out/x.mp4
```

### 模板 7：AI 分镜一键优化 & 粗剪删除清单标准汇报模板

```text
粗剪/优化完成 ｜ 成片 40.28s（原素材 58.41s，删减 31%）
- 顺序与重复：修正第 3 段内 2 个因果倒置镜头；保留第 2 遍更顺畅台词（同录音偏移对齐）。
- 删减明细（源起止｜内容｜一句依据）：
  6.24–7.98｜「呃…然后那个」｜句内口水词（已成对标 filler）
  22.10–28.44｜重述「速度很快」｜同义反复，留 31.2s 那遍
- 占比口径：静音+口水词 19%｜含删重复 31%｜花字候选 3 处已保留（未误删）
- 接缝核验：无动作倒退、无表情突变、无重复相似画面；切点距词边界均 ≥0.08s
```

---
