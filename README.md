# Character Skill Pipeline

> 从聊天记录到可调用 AI 角色技能卡的全自动工程流水线。

## 这是什么

一个标准化的方法论 + 工具包，能把任何人的聊天记录转化为一个 AI 可以直接加载并稳定扮演的角色技能卡。

```
聊天记录 -> 6维特征提取 -> 四模块技能卡 -> 质检迭代 -> 发布
```

## 快速开始

### 1. 准备聊天记录
将聊天记录整理为纯文本，格式：`发言人: 内容`，每行一条。

### 2. 运行 Python 预分析（推荐）

```bash
python scripts/stats.py record.txt output/stats.json
python scripts/freq.py record.txt [角色名] output/freq.json
python scripts/extract.py record.txt [角色名] output/extract.json
```

### 3. 交给 AI

将 record.txt + 三份 JSON + PIPELINE.md 提交给 AI，AI 从结构化数据直接开始语义分析。

### 4. 获得产物
```
output/
├── analysis/character_analysis_vFinal.md
├── skills/skill_v1.md, skill_v2.md
├── logs/full_process_log.md
├── changelog.md / README.md / FILE_INDEX.md / next_session.md
```

## 项目结构
```
├── README.md / PIPELINE.md / .gitignore
├── templates/
│   ├── skill_template.md
│   └── analysis_template.md
└── scripts/
    ├── stats.py          ← 发言统计 + 句长分布
    ├── freq.py           ← 词频 + N-gram + 句尾标记
    ├── extract.py        ← 称呼/情绪词/标点/虚词
    ├── fill_template.py  ← 结构化数据填入模板
    ├── export.py         ← 创建产物目录 + 导出文件
    └── index_gen.py      ← 自动生成 FILE_INDEX
```

## 方法论核心
1. 数据驱动 — 角色规则从语料提取
2. 分层约束 — 语气->词汇->句式->行为
3. 量化可验证 — "频率>=80%" 优于 "偶尔"
4. 约束+禁止对等 — 每个"必须"都有"绝对不能"

详见 PIPELINE.md。MIT License.
