"""词频 + N-gram + 句尾标记统计。"""
import re, json, sys
from collections import Counter
from pathlib import Path

def parse_speaker(path: str, speaker: str) -> list[str]:
    """提取指定发言人的全部消息内容。"""
    msgs = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            sep = ": " if ": " in line else "："
            if sep not in line:
                continue
            s, c = line.split(sep, 1)
            if s.strip() == speaker:
                msgs.append(c.strip())
    return msgs

def tokenize(text: str) -> list[str]:
    """简单分词：按字符切，合并常见多字词。"""
    # 提取连续的中文/英文/数字作为 token
    tokens = re.findall(r"[\u4e00-\u9fff]+|[a-zA-Z]+|\d+|[^\s]", text)
    return [t for t in tokens if len(t) >= 1]

def ending_stats(msgs: list[str]) -> dict:
    """统计句尾标记。"""
    endings = Counter()
    total = 0
    for m in msgs:
        if m:
            total += 1
            # 找最后一个非空字符
            last = m.rstrip()[-1] if m.rstrip() else ""
            endings[last] += 1
            # 找最后一个"词"
            if len(m.rstrip()) >= 2:
                endings[m.rstrip()[-2:]] += 1
    return {"total_sentences": total, "last_char": dict(endings.most_common(30))}

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "record.txt"
    speaker = sys.argv[2] if len(sys.argv) > 2 else None

    # 如果没有指定发言人，用 stats.json 的 top_speaker
    if not speaker:
        try:
            with open("stats.json", encoding="utf-8") as f:
                stats = json.load(f)
            speaker = stats["top_speaker"]
        except FileNotFoundError:
            print("[freq] need speaker name or stats.json; run stats.py first")
            sys.exit(1)

    msgs = parse_speaker(path, speaker)

    # 词频
    word_counter = Counter()
    bigram_counter = Counter()
    for m in msgs:
        tokens = tokenize(m)
        word_counter.update(tokens)
        for i in range(len(tokens) - 1):
            bigram_counter[f"{tokens[i]}{tokens[i+1]}"] += 1

    result = {
        "speaker": speaker,
        "total_messages": len(msgs),
        "top_words": dict(word_counter.most_common(50)),
        "top_bigrams": dict(bigram_counter.most_common(30)),
        "endings": ending_stats(msgs),
    }

    out = sys.argv[3] if len(sys.argv) > 3 else "freq.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"[freq] {len(msgs)} msgs from '{speaker}' -> {out}")
    print(f"[freq] top words: {list(word_counter.most_common(10))}")

if __name__ == "__main__":
    main()
