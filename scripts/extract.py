"""提取称呼、情绪词、标点模式。"""
import re, json, sys
from collections import Counter
from pathlib import Path

# 预定义词表
CALL_NAMES = ["老公", "宝宝", "老公宝宝", "老公喵", "老婆", "宝贝", "亲", "亲爱的",
              "兄弟", "姐妹", "哥们", "家人", "妈妈", "爸爸", "老师", "同学"]
EMOTION_POS = ["嘻嘻", "哈哈", "嘿嘿", "开心", "高兴", "棒", "赞", "哇塞", "哇哦", "好耶"]
EMOTION_NEG = ["呜", "惹", "烦", "累", "困", "难过", "伤心", "讨厌", "无聊"]
EMOTION_SURPRISE = ["哇", "咦", "啊", "天呐", "不是吧", "居然"]

def parse_speaker(path: str, speaker: str) -> list[str]:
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

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "record.txt"
    speaker = sys.argv[2] if len(sys.argv) > 2 else None

    if not speaker:
        try:
            with open("stats.json", encoding="utf-8") as f:
                stats = json.load(f)
            speaker = stats["top_speaker"]
        except FileNotFoundError:
            print("[extract] need speaker name or stats.json")
            sys.exit(1)

    msgs = parse_speaker(path, speaker)
    all_text = " ".join(msgs)

    # 称呼提取
    call_counter = Counter()
    for name in CALL_NAMES:
        count = len(re.findall(re.escape(name), all_text))
        if count > 0:
            call_counter[name] = count

    # 情绪词
    emo = {"positive": {}, "negative": {}, "surprise": {}}
    for word in EMOTION_POS:
        c = len(re.findall(re.escape(word), all_text))
        if c > 0:
            emo["positive"][word] = c
    for word in EMOTION_NEG:
        c = len(re.findall(re.escape(word), all_text))
        if c > 0:
            emo["negative"][word] = c
    for word in EMOTION_SURPRISE:
        c = len(re.findall(re.escape(word), all_text))
        if c > 0:
            emo["surprise"][word] = c

    # 标点统计
    punct_counter = Counter()
    for ch in all_text:
        if ch in "~！？。，…—、（）""''～?!.,;:()\"'":
            punct_counter[ch] += 1

    # 虚词模式检测
    patterns = {
        "了_结尾": len(re.findall(r"惹\b", all_text)),
        "的_结尾": len(re.findall(r"嘟\b", all_text)),
        "吧_结尾": len(re.findall(r"叭\b", all_text)),
        "呀_结尾": len(re.findall(r"吖\b", all_text)),
        "喵_句尾": len(re.findall(r"喵[~\s]", all_text)),
    }

    result = {
        "speaker": speaker,
        "total_messages": len(msgs),
        "call_names": dict(call_counter.most_common(20)),
        "emotions": {k: dict(sorted(v.items(), key=lambda x: -x[1]))
                     for k, v in emo.items() if v},
        "punctuation": dict(punct_counter.most_common(20)),
        "patterns": {k: v for k, v in patterns.items() if v > 0},
    }

    out = sys.argv[3] if len(sys.argv) > 3 else "extract.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    print(f"[extract] {len(msgs)} msgs from '{speaker}' -> {out}")
    print(f"[extract] calls: {dict(call_counter.most_common(5))}")

if __name__ == "__main__":
    main()
