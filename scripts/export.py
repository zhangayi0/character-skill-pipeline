"""创建产物目录结构并输出全部文件。"""
import json, os, sys, shutil
from pathlib import Path
from datetime import datetime

OUTPUT_TREE = {
    "analysis": "character_analysis_vFinal.md",
    "skills": ["skill_v1.md", "skill_v2.md"],
    "logs": "full_process_log.md",
}

def create_output(output_dir: str, files: dict[str, str], meta: dict):
    """创建输出目录并写入文件。files: {rel_path: content}"""
    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)

    written = []
    for rel_path, content in files.items():
        full = root / rel_path
        full.parent.mkdir(parents=True, exist_ok=True)
        with open(full, "w", encoding="utf-8") as f:
            f.write(content)
        written.append(rel_path)

    # 生成 README
    readme_content = f"""# {meta.get('role_name', '[角色名]')} — 构建摘要

- 目标角色：{meta.get('role_name', '[角色名]')}
- 数据来源：{meta.get('source', 'record.txt')}（{meta.get('total_msgs', '?')} 条）
- 最终版本：{meta.get('version', 'v2')}
- 自评得分：{meta.get('score', '?')}/10
- 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}

{meta.get('summary', '')}
"""
    with open(root / "README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    written.append("README.md")

    # 生成 changelog
    changelog = meta.get("changelog", "## v1 -> v2\n- (待填充)")
    with open(root / "changelog.md", "w", encoding="utf-8") as f:
        f.write(f"# Changelog\n\n{changelog}\n")
    written.append("changelog.md")

    # 生成 FILE_INDEX
    index_lines = ["# FILE_INDEX\n"]
    for w in sorted(written):
        index_lines.append(f"- `{w}`")
    with open(root / "FILE_INDEX.md", "w", encoding="utf-8") as f:
        f.write("\n".join(index_lines) + "\n")
    written.append("FILE_INDEX.md")

    # 生成 next_session
    ns_content = f"""# Next Session Card

## 项目进度
- ✅ 角色选择：{meta.get('role_name', '[角色名]')}
- ✅ 6维特征提取
- ✅ 技能卡生成 + 质检（{meta.get('score', '?')}/10）
- ✅ 全部产物输出

## 下一轮目标
1. 运行 v2 技能卡测试
2. 对比输出与原始语料
3. 根据反馈迭代到 v3

## 必读文件
1. skills/skill_v2.md
2. record.txt
3. logs/full_process_log.md
"""
    with open(root / "next_session.md", "w", encoding="utf-8") as f:
        f.write(ns_content)
    written.append("next_session.md")

    print(f"[export] {len(written)} files written to {root}/")
    for w in sorted(written):
        print(f"  {w}")

def main():
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "output"
    meta_path = sys.argv[2] if len(sys.argv) > 2 else None

    meta = {}
    if meta_path and Path(meta_path).exists():
        with open(meta_path, encoding="utf-8") as f:
            meta = json.load(f)

    # placeholder files — AI 负责填充实际内容
    files = {
        "analysis/character_analysis_vFinal.md": "# 角色语言特征分析\n\n(待AI填充 — 基于 stats.json + freq.json + extract.json 的6维分析)\n",
        "skills/skill_v1.md": "# 技能卡 v1\n\n(待 fill_template.py 或 AI 生成)\n",
        "skills/skill_v2.md": "# 技能卡 v2\n\n(待AI迭代后生成)\n",
        "logs/full_process_log.md": "# 完整过程日志\n\n(待AI在流水线执行过程中逐条记录)\n",
    }
    create_output(output_dir, files, meta)

if __name__ == "__main__":
    main()
