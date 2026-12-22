# LibTV Skills（社区精选重构版）

<p align="center">
  <strong>从 88,000+ LibTV 技能库深度筛洗与跨平台重构的 16 个高频 AI 视频、短剧漫剧与电商带货 Agent Skills + 本地 CLI 工具链</strong><br/>
  非官方社区开源整理版 · 彻底剥离闭源云端耦合 · 面向 <b>Claude Code · Cursor · Codex · Antigravity · OpenCode · OpenClaw</b>，纯本地可验证。
</p>

<p align="center">
  <a href="./README_EN.md">English README</a> ·
  <a href="#-一键安装">一键安装</a> ·
  <a href="#-16-大王牌技能全景">16 大技能全景</a> ·
  <a href="#-高频实战组合配方">实战组合配方</a> ·
  <a href="#-随包本地-cli-工具链">本地 CLI 工具</a> ·
  <a href="./examples/short-drama-15s-workflow.md">短剧 Demo</a> ·
  <a href="./examples/ecommerce-30s-campaign.md">电商 Demo</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Skills-16_Curated-blue" alt="16 Skills"/>
  <img src="https://img.shields.io/badge/CLI_Tools-16_Python_Scripts-green" alt="16 CLI Scripts"/>
  <img src="https://img.shields.io/badge/Format-Agent_Skills_Standard-purple" alt="Agent Skills Standard"/>
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="MIT License"/>
</p>

---

## 为什么做这个仓库？

市面上很多 AI 视频 / 电商 Prompt 集合存在四个致命痛点：
1. **动辄几十 MB 的未整理大杂烩**：塞满几千个重复、断链、带私货的碎片文件，塞进 Agent 上下文直接 Token 爆炸；
2. **深度耦合单一闭源平台**：指令里满是外部私有画布工具名和云端 API 凭据，在 Claude Code / Cursor / 即梦 / 可灵里根本跑不通；
3. **只有空泛口号，没有工程门禁**：口播字数超速、角色换镜崩脸、分镜越轴、MJ 参数写错全靠肉眼猜；
4. **缺最能变现的实操赛道**：小红书爆款种草、千川 40+ 选题弹药库、详情页线框到长图、视频抽帧与配色反推往往缺失。

**`libtv-skills`（社区精选重构版）彻底重构并解决了以上所有问题：**
- **极简高密度**：全库仅保留 **16 个高频刚需核心 Skill**，每个 `SKILL.md` 控制在 100–200 行内（`<16 KB`），按需渐进加载 `references/`；
- **100% 跨平台中立**：彻底剥离闭源云端依赖与硬编码路径，原生适配 Seedance 2.5/2.0（即梦）、可灵 Kling 3.0/4.0、Wan 3.0、MiniMax H3、Midjourney V8.2、Flux 与本地 FFmpeg；
- **附带 16 个实测通过的本地 Python 工具**：覆盖口播语速密度校验、视频抽帧、K-means 配色提取、分镜 CSV 编译、角色锁表检查、病毒传播打分、MJ 提示词质检与声明式 EDL 本地剪辑；
- **CI 自动化质量门禁**：内置 [`scripts/validate_skills.py`](scripts/validate_skills.py) 强制校验 YAML 规范、零断链、零硬编码与全脚本冒烟测试。

---

## 🚀 一键安装

### 方式 1：`npx skills` 一键安装（推荐，支持 Claude Code / Cursor / Codex / Antigravity / OpenCode）

```bash
npx skills add wyun100/libtv-skills
```

### 方式 2：Claude Code 插件市场安装

```bash
/plugin marketplace add wyun100/libtv-skills
/plugin install libtv-skills
```

### 方式 3：Git 克隆到本地技能目录

```bash
# 全局安装到 ~/.agents/skills 或 ~/.claude/skills
git clone https://github.com/wyun100/libtv-skills.git
cp -r libtv-skills/skills/* ~/.agents/skills/
```

---

## 📦 16 大王牌技能全景

### 🛒 赛道一：电商带货、小红书种草与付费投流（5 Skills）

| Skill Slug | 核心能力 | 随包工具 / 资产 |
| --- | --- | --- |
| [`ecommerce-viral-remake`](skills/ecommerce-viral-remake/SKILL.md) | 口播同款复刻、爆款逐帧拉片、电商 30s TVC 批量裂变、黄金 3 秒 20 套钩子库 | `check_oral_script.py`（口播密度/时长校验 CLI） |
| [`qianchuan-ad-factory`](skills/qianchuan-ad-factory/SKILL.md) | 品牌 Brief 四段式解剖、千川 40+ 选题弹药库、换人复刻、TikTok 出海 UGC 与合规测试卡 | 选题弹药库 & 单条测试卡模板 |
| [`ecommerce-visual-studio`](skills/ecommerce-visual-studio/SKILL.md) | 评论洞察挖痛点、高点击/极简轻奢主图、375px 线框到 750px 16 屏详情页、虚拟模特与亚马逊 A+ | 详情页全流程 & 亚马逊 Listing 规范 |
| [`commercial-product-shoot`](skills/commercial-product-shoot/SKILL.md) | 服饰穿搭换装、美妆珠宝光学、3C Apple 风暗棚、汽车大片、美食微距拉丝热气与高奢 TVC | 分品类布光与微距动态词典 |
| [`xiaohongshu-seeding-kit`](skills/xiaohongshu-seeding-kit/SKILL.md) | 小红书 15s 真人生活流种草视频（去硬广味）+ 3:4 封面/内页成套图文 + 鱼眼手写体爆款海报 | 钩子库、人设库、版式配色矩阵 |

### 🎬 赛道二：AI 短剧与漫剧工业化全链路（5 Skills）

| Skill Slug | 核心能力 | 随包工具 / 资产 |
| --- | --- | --- |
| [`short-drama-script`](skills/short-drama-script/SKILL.md) | 原创短剧筹备、网文/小说忠实改编、微短剧黄金三集钩子卡点、台词容量硬门与冷读会诊 | 题材卡写法 & 分集模板 |
| [`director-storyboard`](skills/director-storyboard/SKILL.md) | 空间演算、180° 轴线与视线流量、四类转场边界契约、贪心合并与反僵尸运动 | `build_shotlist.py`、`shotlist-template.csv` |
| [`asset-consistency`](skills/asset-consistency/SKILL.md) | M0/M1/M2 资产分层、角色三视图/表情九宫格、场景空间卡、主光源与音色跨镜锁定 | 跨场资产守恒协议 |
| [`short-drama-pipeline`](skills/short-drama-pipeline/SKILL.md) | 六阶段短剧/漫剧制片门禁、草稿验证升正片策略与结构化台账闭环 | `check_episode_plan.py`、`check_character_lock.py`、`build_shot_table.py`、`prompt_lint.py` |
| [`action-and-acting-director`](skills/action-and-acting-director/SKILL.md) | 武打仙侠动作因果链、L1–L4 受力反馈与一镜到底稳态法则 + 六维文戏与 50 组微表情词典 | 动作/表演物理分解库 |

### 🎥 赛道三：多模型视频 & 生图提示词核心引擎（3 Skills）

| Skill Slug | 核心能力 | 随包工具 / 资产 |
| --- | --- | --- |
| [`seedance-video-prompt`](skills/seedance-video-prompt/SKILL.md) | Seedance 2.5/2.0 双路线六段式编译器、`@素材` 职责锁死、可灵/Wan 3.0/MiniMax H3 语法与穿帮修复 | `prompt_builder.py`（真人实拍五层组装器） |
| [`cinematic-image-prompt`](skills/cinematic-image-prompt/SKILL.md) | Midjourney V8.2 / Seedream / Flux 去塑料感光学语法、电影大师四轴签名与东方美学词典 | `virality_score.py`、`check_mj_prompts.py` |
| [`video-reverse-prompt`](skills/video-reverse-prompt/SKILL.md) | 参考视频智能抽帧拉片 + 参考图 K-means 量化配色/影调提取，反推多平台可复刻提示词 | `extract_frames.py`、`extract_palette.py`、`platform-presets.json` |

### ✂️ 赛道四：纯本地后期剪辑、知识科普与风格外挂（3 Skills）

| Skill Slug | 核心能力 | 随包工具 / 资产 |
| --- | --- | --- |
| [`video-post-edit`](skills/video-post-edit/SKILL.md) | 纯本地 FFmpeg + Python 口播去气口粗剪、单行字幕花字、画中画分屏与声明式 `edit.json` EDL 渲染 | `cut.py`、`edl.py`、`split.py`、`vo_scenes.py`、`frames.py` |
| [`knowledge-explainer-video`](skills/knowledge-explainer-video/SKILL.md) | 长短文稿转视频分流、Vox 纸质剪报拼贴解说片、产品官网发布片动效与无露脸讲解成片 | Vox 海报公式 & 发布片设计体系 |
| [`genre-style-packs`](skills/genre-style-packs/SKILL.md) | 可插拔 5 大热门垂直画风外挂：东方美学国风 / 二次元新海诚 / 硬科幻机甲 / 悬疑规则怪谈 / MV 卡点 ASMR | 5 大垂直赛道风格词库 |

---

## 🔥 高频实战组合配方

- **做一个爆量千川 / 抖音带货项目**：
  `qianchuan-ad-factory`（出 40+ 选题与测试卡）→ `ecommerce-viral-remake`（写口播 + 跑语速校验）→ `seedance-video-prompt`（编成片提示词）→ `video-post-edit`（本地去气口加字幕）
- **做小红书全套爆款种草**：
  `xiaohongshu-seeding-kit`（15s 种草脚本或 3:4 封面内页）+ `commercial-product-shoot`（高质感商品布光）
- **从零做一部 60 集 AI 短剧 / 漫剧**：
  `short-drama-script` → `asset-consistency` → `director-storyboard` → `action-and-acting-director` → `seedance-video-prompt` → `short-drama-pipeline`（全流程门禁锁表）
- **看到同行爆款视频 / 神仙参考图想一键复刻**：
  `video-reverse-prompt`（抽帧 + 提取 K-means 色板反推骨架）→ `ecommerce-viral-remake` 或 `seedance-video-prompt`（替换人货景生成新变体）

---

## 🛠️ 随包本地 CLI 工具链

所有 Python 工具均已完成 Windows / macOS / Linux UTF-8 跨平台加固，可直接独立运行：

```bash
# 1. 口播脚本字数密度与时间轴校验（默认 30s，3.5-4.5 字/秒）
python skills/ecommerce-viral-remake/scripts/check_oral_script.py --demo

# 2. Seedance 2.5 真人实拍质感提示词组装（追加 --no-negative 禁负向词）
python skills/seedance-video-prompt/scripts/prompt_builder.py \
  --subject "宋代茶室青瓷茶壶" --micro "热气轻升、指尖缓缓压住壶盖" --no-negative

# 3. 参考图 K-means 主色板、冷暖关系与明度对比度提取（需 Pillow + NumPy）
python skills/video-reverse-prompt/scripts/extract_palette.py path/to/ref.jpg --k 6

# 4. 六维病毒传播力门禁打分（>=80 PASS / 70-79 WARN / <70 FAIL）
python skills/cinematic-image-prompt/scripts/virality_score.py \
  --hook 88 --retention 84 --benefit 86 --dialogue 82 --craft 85 --compliance 90

# 5. 一键运行全仓库自动化质量门禁（校验 16 个 Skill + 零断链 + 全脚本冒烟测试）
python scripts/validate_skills.py
```

---

## 📖 实战示例

- [实战 Demo 1：古装武侠 15 秒短剧全链路](examples/short-drama-15s-workflow.md)
- [实战 Demo 2：电商 30 秒带货 + 千川测试卡 + 病毒打分闭环](examples/ecommerce-30s-campaign.md)

---

## 开源声明与协议

本项目为 **非官方社区精选与跨平台开源重构版本**，与 LibTV 官方无任何隶属或授权关系。仓库中的所有技能均以 **跨平台通用方法论** 重新提炼、结构化重构并经过工程校验，不含任何第三方闭源平台私有接口、云端凭据或未脱敏原始打包搬运。

本项目采用 [MIT License](LICENSE) 开源，欢迎 Star、Fork 与 PR 一起共建更好用的 AI 视频、短剧与电商创作者技能生态！
