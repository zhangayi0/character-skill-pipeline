"""发言统计：条数、占比、句长分布。"""
import re, json, sys
from collections import Counter
from pathlib import Path

def parse_record(path: str) -> list[tuple[str, str]]:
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
            msgs.append((s.strip(), c.strip()))
    return msgs

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "record.txt"
    msgs = parse_record(path)
    counter = Counter(s for s, _ in msgs)
    total = len(msgs)
    speakers = {}
    for speaker, count in counter.most_common():
        speaker_msgs = [c for s, c in msgs if s == speaker]
        lengths = [len(c) for c in speaker_msgs]
        speakers[speaker] = {
            "count": count,
            "pct": round(count / total * 100, 1),
            "avg_len": round(sum(lengths) / len(lengths), 1),
            "min_len": min(lengths),
            "max_len": max(lengths),
            "len_dist": {
                "0_5": sum(1 for l in lengths if l <= 5),
                "6_15": sum(1 for l in lengths if 6 <= l <= 15),
                "16_30": sum(1 for l in lengths if 16 <= l <= 30),
                "31_60": sum(1 for l in lengths if 31 <= l <= 60),
                "60_plus": sum(1 for l in lengths if l > 60),
            }
        }
    top_speaker = counter.most_common(1)[0][0]
    result = {
        "file": str(Path(path).resolve()),
        "total_messages": total,
        "unique_speakers": len(counter),
        "top_speaker": top_speaker,
        "speakers": speakers,
    }
    out = sys.argv[2] if len(sys.argv) > 2 else "stats.json"
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"[stats] {total} msgs, {len(counter)} speakers -> {out}")

if __name__ == "__main__":
    main()
