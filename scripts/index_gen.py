"""扫描产物目录，自动生成 FILE_INDEX.md。"""
import sys
from pathlib import Path

def main():
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "output"
    root = Path(output_dir)
    if not root.exists():
        print(f"[index] directory not found: {output_dir}")
        sys.exit(1)

    lines = ["# FILE_INDEX", "", f"| # | 文件 | 用途 |", "|---|------|------|"]
    idx = 0
    for f in sorted(root.rglob("*")):
        if f.is_dir():
            continue
        idx += 1
        rel = f.relative_to(root)
        # auto-generate purpose based on directory
        if "analysis" in str(rel):
            purpose = "特征分析"
        elif "skill_v1" in str(rel):
            purpose = "第一版技能卡"
        elif "skill_v2" in str(rel):
            purpose = "迭代终版技能卡"
        elif "log" in str(rel).lower():
            purpose = "过程日志"
        elif "change" in str(rel).lower():
            purpose = "迭代变更记录"
        elif "README" in str(rel):
            purpose = "构建摘要"
        elif "INDEX" in str(rel):
            purpose = "文件索引"
        elif "next" in str(rel).lower():
            purpose = "下一轮状态卡"
        else:
            purpose = "产物文件"
        lines.append(f"| {idx} | `{rel}` | {purpose} |")

    out = root / "FILE_INDEX.md"
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"[index] {idx} files indexed -> {out}")

if __name__ == "__main__":
    main()
