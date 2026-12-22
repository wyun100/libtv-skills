---
name: director-storyboard
description: "电影级导演分镜与运镜调度技能。涵盖分镜台账与贪心合并、四类转场边界契约、空间演算与 180° 轴线防护、视线流量与关系压力构图、KSR 导演原则与反僵尸运动，内置结构化分镜编译脚本 build_shotlist.py。触发词：拆分镜、分镜表、导演调度、运镜设计、镜头语言、轴线检查、景别规划。"
---

# 导演分镜与运镜调度（director-storyboard）

本技能把已定稿的文字剧本转化为**空间严密、情绪递进、可直接落拍或编译成 AI 视频提示词的电影级分镜表**，并配备本地脚本将结构化分镜 JSON 一键编译为 CSV 分镜台账与逐镜提示词文本。

## 1. 核心职责与上下游边界

- **输入**：单集/单场剧本 + 角色与场景资产设定（可选）。
- **输出**：场次空间俯视站位说明 + 逐镜结构化分镜表（Markdown / JSON / CSV）+ 四类转场衔接契约。
- **接力边界**：
  - 资产三视图与跨镜锚点锁死 → `asset-consistency`
  - 武打一镜到底拆招与文戏微表情细化 → `action-and-acting-director`
  - 编译为 Seedance 2.5 / 可灵 / Wan 3.0 最终视频提示词 → `seedance-video-prompt`

## 2. 导演分镜 7 条硬铁律

1. **先定空间地图，再写第一镜**：每场开拍前必须锁死空间布局（门窗位置、主光源方向、角色 A/B 相对左右朝向），严禁镜头间瞬移或左右关系反转。
2. **180° 轴线零越界**：双人对峙或对话戏必须守住动作轴线（A 在画左朝右看、B 在画右朝左看）；如需越轴，必须用中性过肩镜、跟拍移动镜或全景重建镜过渡。
3. **镜头动机服从关系压力**：景别切换必须有戏剧理由——远/全景建空间与孤立感、中景演交互与站位、近/特写抓心理裂变与关键道具，严禁机械式“远中近特”流水账。
4. **贪心合并与时长预算**：根据目标视频模型单镜时长上限（如 5s / 10s / 15s），将同一空间连续动作合理合并为高信息量长镜，避免无意义的 1 秒碎切。
5. **反僵尸运动（Anti-Zombie Motion）**：每镜主体与环境必须有自然微动作或物理阻尼（重心转移、呼吸起伏、视线先行于转头、布料随风滞后），禁止人物像木偶般僵立念词。
6. **四类转场边界契约**：相邻两镜交接必须显性标注转场方式——「尾帧续接（动作连贯）」「动作剪辑（同动作换景别）」「反应切（台词/声画错位切听者）」「时空硬切（转场建立新锚点）」。
7. **一镜一主运动**：单个 AI 视频镜头最多安排 1 种主运镜（如缓慢推进 / 弧形环绕 / 固定机位），禁止同时叠加推、拉、摇、移、变焦导致画面崩坏。

## 3. 标准分镜工作流与本地脚本

### 步骤 1：场次空间与情绪弧线定调
列出本场「空间坐标」「光线动机」「情绪曲线（起点 → 爆发点 → 落点）」「主/副视觉锚点」。

### 步骤 2：逐镜切分与结构化 JSON 输出
按 [assets/shotlist-template.csv](assets/shotlist-template.csv) 字段规范输出分镜 JSON，字段包含 `shot_id`、`duration`、`shot_size`、`camera_move`、`subject_action`、`dialogue`、`transition`、`prompt`。

### 步骤 3：使用本地脚本一键导出 CSV 台账与逐镜提示词
```bash
# 将结构化分镜 JSON 编译为分镜表 CSV + 每镜独立提示词 .txt
python scripts/build_shotlist.py shots.json --out-dir ./out_shotlist

# 查看脚本帮助
python scripts/build_shotlist.py --help
```

## 4. 深入参考资料（按需加载）

- 空间演算、180° 轴线、视线流量与反僵尸运动技法：[references/camera-blocking-and-axis.md](references/camera-blocking-and-axis.md)
- 分镜台账、贪心合并与转场边界模板库：[references/storyboard-templates.md](references/storyboard-templates.md)
- 摄影指导工艺与常见分镜崩坏避坑清单：[references/craft-and-pitfalls.md](references/craft-and-pitfalls.md)
