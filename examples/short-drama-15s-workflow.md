# 实战 Demo 1：古装武侠 15 秒短剧全链路（剧本 → 分镜 → Seedance 2.5 → 质检）

本示例演示如何串联本仓库中的 4 个短剧与提示词技能，把一句话武侠脑洞落成可直接出片的 **15 秒高燃短剧分镜与 Seedance 2.5 提示词**，并用随包本地脚本完成自动化门禁校验。

> **调用链**：`short-drama-script` → `asset-consistency` → `director-storyboard` → `seedance-video-prompt` + `short-drama-pipeline`

---

## 1. 立项与角色锚点锁死（`asset-consistency`）

- **单集目标**：15 秒（3 镜 × 5 秒），竖屏 `9:16`，冷雨夜破庙对峙。
- **M2 主角锚点（`CHAR_LIN`）**：28 岁冷峻剑客林渊，玄青粗麻斗笠半遮眉眼，深靛蓝窄袖劲装湿透贴肩，左颊一道浅旧刀疤，右手反握无穗乌木鞘长剑。
- **空间与主光动机（`LOC_TEMPLE`）**：破败木檐庙门，左后方冷蓝月光与雨丝斜切勾勒人物轮廓，右前方门内一盏残烛透出微弱 2800K 暖光。

---

## 2. 结构化分镜 JSON（`director-storyboard`）

将以下内容保存为 `wuxia_shots.json`，即可用本地脚本一键编译为 CSV 分镜表与逐镜提示词：

```json
[
  {
    "shot_id": "S01",
    "narrative_function": "建立暴雨破庙冷峻对峙氛围",
    "emotion_goal": "压抑蓄力",
    "q1_action_now": "玄青斗笠剑客伫立木檐下，右手缓慢按住乌木剑柄",
    "q2_just_happened": "暴雨突至，门外传来马蹄急停声",
    "q3_who_relationship": "主角林渊独自守门迎敌",
    "q4_camera_position": "中景平视，人物居画左三分线",
    "q5_lens": "50mm 定焦缓慢推进",
    "q6_lighting": "左后方冷蓝月光勾勒雨丝，右前方门缝微弱暖烛",
    "q7_environment": "湿滑青石阶、破败木檐与密集雨帘",
    "duration_sec": 5,
    "aspect_ratio": "9:16",
    "character_refs": ["CHAR_LIN"],
    "prompt_en_terms": "50mm lens, slow push-in, 35mm film grain"
  },
  {
    "shot_id": "S02",
    "narrative_function": "物理动作引爆紧张冲突",
    "emotion_goal": "寒意骤升",
    "q1_action_now": "右手拇指猛推剑格弹出三寸寒光，剑脊震落雨珠",
    "q2_just_happened": "手掌刚刚握紧乌木剑柄",
    "q3_who_relationship": "剑客亮剑示威",
    "q4_camera_position": "近景特写腰侧剑鞘",
    "q5_lens": "85mm 浅景深固定微震",
    "q6_lighting": "冷蓝刀锋高光与雨滴逆光",
    "q7_environment": "湿透深靛蓝衣袖与飞溅雨丝",
    "duration_sec": 5,
    "aspect_ratio": "9:16",
    "character_refs": ["CHAR_LIN"],
    "prompt_en_terms": "85mm macro close-up, shallow depth of field"
  }
]
```

运行分镜表编译脚本：

```bash
python skills/director-storyboard/scripts/build_shotlist.py wuxia_shots.json --out-dir ./out_wuxia
```

---

## 3. Seedance 2.5 六段式成品提示词（`seedance-video-prompt`）

以 **S02–S03 合并 10 秒高燃拔剑镜头** 为例（直接可复制到即梦 Seedance 2.5）：

```text
【素材职责】@图片1 作为剑客林渊面部、左颊浅疤与深靛蓝湿衣外观唯一参考；@图片2 作为暴雨破庙木檐与冷月残烛环境唯一参考。
【承接初态】承接上一镜雨檐静立姿态，林渊位于画面左侧三分线，右手拇指已抵在乌木剑柄护手处，肩头衣料被雨水浸透反光。
【画面主体与环境】中近景 9:16 竖屏，前景有垂落雨帘微虚化，左后方冷蓝月光勾出斗笠边缘与湿发轮廓，右前方门缝透出暖琥珀烛光。
【时间轴与动作表演】0–3秒：右手拇指发力顶开剑格，长剑滑出三寸泛起冷白锋芒，剑脊震落一排细碎水珠；3–7秒：重心微沉，斗笠缓缓抬起 15 度露出凌厉目光与微收下颌；7–10秒：目光死锁画右门外，嘴角极轻一动后定格。
【摄影与运镜】50mm 电影定焦浅景深，机位以极稳速度向人物面部缓推 15%，保持 35mm 胶片细颗粒与真实潮湿空气感，无画面文字与字幕。
【声音与对白】暴雨急敲青瓦的密集底噪，第 2 秒伴随清脆金属出鞘摩擦声；第 6 秒林渊以低沉微哑男声开口：“等了三年，刀还没生锈吧。” 无背景音乐。
```

---

## 4. 一键运行脚本质检（`short-drama-pipeline`）

若采用自动化六段式英文键门禁流程，可用 `prompt_lint.py` 自动打分体检：

```bash
python skills/short-drama-pipeline/scripts/prompt_lint.py shot_01.md --duration 6 --kind video
```

配合 `check_episode_plan.py`、`check_character_lock.py` 与 `build_shot_table.py`，即可确保整季 60 集短剧角色资产零漏锁、时长零越界。
