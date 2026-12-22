# 附录 F · virality_score.py（六维加权打分器）

# 说明：本 Skill 以文本方案交付，不随附可执行脚本运行环境。
# 因此本文件以**代码块形式**给出打分器实现与评分权重表，由 Agent 在 S7 阶段**手工套用**：
# 逐维打分 → 按权重加权 → 得出总分 → 对照门禁二阈值判定交付等级。

"""
六维加权打分器（手工套用版）

评分维度来源于 SKILL.md 的三条台词量化铁律与病毒广告核心机制：
  1. 钩子强度 Hook        —— 来源：铁律一覆盖率 + 钩子公式（附录 C）
  2. 完播留存 Retention   —— 来源：六维拆解维度二（附录 B）
  3. 卖点承载 Benefit     —— 来源：铁律二「60% 台词承载买点」+ 卖点承载装置
  4. 台词质量 Dialogue    —— 来源：铁律一覆盖率 + 铁律三「卖点转译买点」
  5. 视听质感 Craft       —— 来源：附录 D 的 11 项硬参数 + 六细节维度
  6. 合规与格式 Compliance —— 来源：合规约束 + 禁止表格 + 反面清单

每维 0-100 分，加权后总分 0-100。
门禁二：>=80 可交付；70-79 需用户明示接受；<70 不得交付。
"""

# ---- 评分权重表 ----
WEIGHTS = {
    "hook":       0.20,  # 钩子强度
    "retention":  0.15,  # 完播留存
    "benefit":    0.20,  # 卖点承载
    "dialogue":   0.15,  # 台词质量
    "craft":      0.20,  # 视听质感
    "compliance": 0.10,  # 合规与格式
}
assert abs(sum(WEIGHTS.values()) - 1.0) < 1e-9

# ---- 各维评分细则（每项 0-100，维度分为各项均值）----
RUBRIC = {
    "hook": [
        "第一帧是否即成立（竖屏前 2 秒 / 横屏第 8 秒前交台词或悬念）",
        "钩子类型是否明确（悬念/反常识/冲突/结果先行/极端测试/提问/奇观）",
        "钩子与卖点是否有呼应关系",
        "是否产出 2-3 个不同类型的钩子变体",
    ],
    "retention": [
        "是否设计 open loop 悬念回路",
        "是否有 second hook（中途再钩）",
        "节奏密度是否匹配片型（竖屏更密）",
        "结尾是否有反转或兑现",
    ],
    "benefit": [
        "卖点数量是否符合片型（竖屏 3 / 横屏 4-6 且分层）",
        "每条卖点是否绑定可见证明",
        "是否优先使用卖点承载装置",
        "卖点是否随剧情递进、无连续堆叠",
    ],
    "dialogue": [
        "台词覆盖率是否落在片型区间",
        "承载买点台词占比是否在 55%-65%",
        "台词中是否无参数原文（术语未入台词）",
        "单句是否简短口语化（冷面角色 <=12 字）",
    ],
    "craft": [
        "六细节维度是否全覆盖",
        "色板是否落成可执行参数（色值/饱和度/色温/肤色）",
        "运镜与切法是否逐镜标注并说明依据",
        "每镜连续性状态是否写进该镜正文",
    ],
    "compliance": [
        "全篇是否无任何表格",
        "是否无字幕（或已声明字幕开关代价）",
        "是否无绝对化用语与贬损性比较",
        "反面清单是否逐条通过",
    ],
}

# ---- 打分函数（手工套用：把人工评分填进 scores 后调用）----
def weighted_score(scores: dict) -> dict:
    """
    scores: {维度名: 0-100 的人工评分}
    返回：{维度名: 加权分, 'total': 总分, 'verdict': 交付判定}
    """
    result = {}
    total = 0.0
    for dim, weight in WEIGHTS.items():
        raw = float(scores.get(dim, 0))
        if not 0 <= raw <= 100:
            raise ValueError(f"{dim} 评分须在 0-100 之间，当前 {raw}")
        weighted = raw * weight
        result[dim] = round(weighted, 2)
        total += weighted
    total = round(total, 2)
    if total >= 80:
        verdict = "可交付"
    elif total >= 70:
        verdict = "需用户明示接受后交付（须列出全部扣分项与修订建议）"
    else:
        verdict = "不得交付，须回到 S4/S5/S6 修订后重打分"
    result["total"] = total
    result["verdict"] = verdict
    return result


# ---- CLI 入口（支持六维参数或 --json，无参跑默认示例）----
def main(argv=None) -> int:
    import argparse
    import json
    import sys

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(
        description="六维加权打分器：>=80 PASS / 70-79 WARN / <70 FAIL"
    )
    parser.add_argument("--hook", type=float, help="钩子强度 (0-100, 权重 0.20)")
    parser.add_argument("--retention", type=float, help="完播留存 (0-100, 权重 0.15)")
    parser.add_argument("--benefit", type=float, help="卖点承载 (0-100, 权重 0.20)")
    parser.add_argument("--dialogue", type=float, help="台词质量 (0-100, 权重 0.15)")
    parser.add_argument("--craft", type=float, help="视听质感 (0-100, 权重 0.20)")
    parser.add_argument("--compliance", type=float, help="合规与格式 (0-100, 权重 0.10)")
    parser.add_argument("--json", dest="json_path", help="包含六维分数的 JSON 文件路径")
    parser.add_argument("--output-format", choices=["text", "json"], default="text", help="输出格式")
    args = parser.parse_args(argv)

    dims = list(WEIGHTS.keys())
    cli_vals = {d: getattr(args, d) for d in dims if getattr(args, d) is not None}

    if args.json_path:
        with open(args.json_path, "r", encoding="utf-8") as f:
            scores = json.load(f)
        if not isinstance(scores, dict):
            parser.error("--json 文件顶层须为 JSON 对象")
        scores = dict(scores)
        scores.update(cli_vals)
    elif cli_vals:
        scores = {d: cli_vals.get(d, 0.0) for d in dims}
    else:
        scores = {"hook": 85, "retention": 80, "benefit": 90,
                  "dialogue": 82, "craft": 88, "compliance": 95}

    out = weighted_score(scores)
    gate = "PASS" if out["total"] >= 80 else ("WARN" if out["total"] >= 70 else "FAIL")
    out["gate"] = gate

    if args.output_format == "json":
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        for k, v in out.items():
            print(k, "=", v)
    return {"PASS": 0, "WARN": 1, "FAIL": 2}[gate]


if __name__ == "__main__":
    import sys
    sys.exit(main())

# ---- Agent 手工套用步骤 ----
# 1. 按 RUBRIC 逐维检查，给出 0-100 的人工评分。
# 2. 调用 weighted_score() 得到加权总分与判定（或手工按 WEIGHTS 相乘求和）。
# 3. 总分 <80 时，在打分报告中列出扣分项与修订建议，回到对应流水线段落修订。
# 4. 总分 70-79 时，列出全部扣分项与修订建议，请用户明示接受后才可交付。
# 5. 打分报告用编号条目输出，不使用表格。
