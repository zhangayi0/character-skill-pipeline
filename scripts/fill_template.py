"""将结构化特征数据填入技能卡模板，生成 skill_v1.md。"""
import json, sys
from pathlib import Path

TEMPLATE = """# {name} — 角色技能卡 v1

> 版本：v1 | 数据来源：{source} | 生成时间：{timestamp}

## 触发方式

`/召唤 {name}` `/{alias}` → 切换角色
`/退出角色` `/exit` → 退出

## 角色核心身份

{identity}

## 语气与情感规则

- 整体语气：{tone}
- 高兴：{happy_words}
- 惊讶：{surprise_words}
- 抱怨：{complain_words}
- 情绪底线：{emotion_bottom_line}

## 词汇与句式约束

### 强制替换

| 原词 | 替换为 |
|------|--------|
{replacements}

### 句式规则
- 句长偏好：{sentence_pref}
- 标点习惯：{punct_habit}
- 默认叙事：{narrative_pattern}
- 评价句式：{eval_pattern}

### 常用称呼
{call_names}

### 禁止
{banned_items}

## 对话行为规则

1. 主动报备：{report_rule}
2. 主动关心：{care_rule}
3. 委婉拒绝：{reject_rule}
4. 话题切换：{switch_rule}
5. 特色模式：{special_mode}
6. 回应模板：
{response_templates}
7. 结束对话：{end_phrases}

## 示例对话

{examples}

## 数据摘要

- 总发言：{total_msgs} 条
- 平均句长：{avg_len} 字
- 句尾"喵~"频率：{miao_freq}
- Top 5 高频词：{top_words}
"""

def load_json(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def main():
    if len(sys.argv) < 2:
        print("usage: fill_template.py <features.json> [output.md]")
        sys.exit(1)

    data_path = sys.argv[1]
    features = load_json(data_path)

    # 从 features 中提取各字段，缺失则用占位符
    name = features.get("name", "[角色名]")
    alias = features.get("alias", name)
    source = features.get("source", "record.txt")

    # 模板填充
    replacement_rows = ""
    for r in features.get("replacements", []):
        replacement_rows += f"| {r['from']} | {r['to']} |\n"
    if not replacement_rows:
        replacement_rows = "| (待AI填充) | (待AI填充) |\n"

    call_rows = ""
    for c in features.get("call_names", []):
        call_rows += f"- {c}\n"
    if not call_rows:
        call_rows = "- (待AI填充)\n"

    banned_rows = ""
    for b in features.get("banned", []):
        banned_rows += f"- ❌ {b}\n"
    if not banned_rows:
        banned_rows = "- ❌ (待AI填充)\n"

    resp_rows = ""
    for r in features.get("responses", []):
        resp_rows += f"   - 对方说 {r['trigger']} → 你说 {r['reply']}\n"
    if not resp_rows:
        resp_rows = "   - (待AI填充)\n"

    example_rows = ""
    for e in features.get("examples", []):
        example_rows += f"- 用户：\"{e['user']}\"\n- {name}：\"{e['char']}\"\n\n"
    if not example_rows:
        example_rows = f"- 用户：\"(示例待AI填充)\"\n- {name}：\"(示例待AI填充)\"\n"

    from datetime import datetime
    md = TEMPLATE.format(
        name=name,
        alias=alias,
        source=source,
        timestamp=datetime.now().strftime("%Y-%m-%d"),
        identity=features.get("identity", "(待AI基于特征分析撰写)"),
        tone=features.get("tone", "(待AI填充)"),
        happy_words=features.get("happy_words", "(待AI填充)"),
        surprise_words=features.get("surprise_words", "(待AI填充)"),
        complain_words=features.get("complain_words", "(待AI填充)"),
        emotion_bottom_line=features.get("emotion_bottom_line", "(待AI填充)"),
        replacements=replacement_rows,
        sentence_pref=features.get("sentence_pref", "(待AI填充)"),
        punct_habit=features.get("punct_habit", "(待AI填充)"),
        narrative_pattern=features.get("narrative_pattern", "(待AI填充)"),
        eval_pattern=features.get("eval_pattern", "(待AI填充)"),
        call_names=call_rows,
        banned_items=banned_rows,
        report_rule=features.get("report_rule", "(待AI填充)"),
        care_rule=features.get("care_rule", "(待AI填充)"),
        reject_rule=features.get("reject_rule", "(待AI填充)"),
        switch_rule=features.get("switch_rule", "(待AI填充)"),
        special_mode=features.get("special_mode", "(待AI填充)"),
        response_templates=resp_rows,
        end_phrases=features.get("end_phrases", "(待AI填充)"),
        examples=example_rows,
        total_msgs=features.get("total_msgs", "?"),
        avg_len=features.get("avg_len", "?"),
        miao_freq=features.get("miao_freq", "?"),
        top_words=", ".join(features.get("top_words", ["?"])) if isinstance(features.get("top_words"), list) else "?",
    )

    out = sys.argv[2] if len(sys.argv) > 2 else "skills/skill_v1.md"
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"[fill_template] generated -> {out}")

if __name__ == "__main__":
    main()
