# -*- coding: utf-8 -*-
"""补录：把 notes/其它图书笔记/vocabulary.md 中 2026-10-25 章节的词条
追加到 data/words.json（book=other）。已在 json 中的 word 跳过。"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VOCAB = ROOT / "notes" / "其它图书笔记" / "vocabulary.md"
WORDS = ROOT / "data" / "words.json"

SECTION = "## 2026-10-25"
CHAPTER = "Urban Geology: How To Find Fossils (And Other Discoveries) In Your City's Buildings"
ADDED = "2026-10-25"


def guess_difficulty(word: str) -> str:
    w = word.lower()
    if len(w) <= 6 and " " not in w:
        return "easy"
    if len(w) >= 12 or " " in w:
        return "hard"
    return "medium"


def main() -> None:
    lines = VOCAB.read_text(encoding="utf-8").split("\n")
    # 截取 2026-10-25 章节到下一个 "## "（含 ---）为止
    start = next(i for i, l in enumerate(lines) if l.strip() == SECTION)
    end = len(lines)
    for i in range(start + 1, len(lines)):
        if lines[i].startswith("## "):
            end = i
            break
    block = lines[start:end]

    entries = []
    cur = None
    for line in block:
        h = re.match(r"^#### (.+)$", line.strip())
        if h:
            if cur:
                entries.append(cur)
            cur = {"word": h.group(1).strip(), "lines": []}
        elif cur is not None:
            cur["lines"].append(line.strip())
    if cur:
        entries.append(cur)

    data = json.loads(WORDS.read_text(encoding="utf-8"))
    seen = {w["word"] for w in data}

    added, skipped = [], []
    for e in entries:
        word = e["word"]
        if word in seen:
            skipped.append(word)
            continue

        pos, meaning, example, prototype = "", "", "", ""
        for l in e["lines"]:
            m = re.match(r"^-\s*\*\*(.+?)\*\*\s*(.*)$", l)
            if not m:
                continue
            key, val = m.group(1), m.group(2).strip()
            if re.fullmatch(r"(n|v|adj|adv|phrase|prep|conj|pron|num|det|int|phr\. v)\./?(n|v|adj|adv|phrase)?", key) and not pos:
                pos, meaning = key + ".", val
            elif key == "原句" and not example:
                example = val.strip("\"")
            elif key == "原型" and not prototype:
                prototype = val

        if not pos:
            pos, meaning = "n.", e["lines"][0] if e["lines"] else ""
        if not prototype:
            prototype = word
        if not example:
            example = CHAPTER

        data.append({
            "word": word,
            "pos": pos,
            "meaning": meaning,
            "example": example,
            "chapter": CHAPTER,
            "book": "other",
            "prototype": prototype,
            "difficulty": guess_difficulty(word),
            "added_date": ADDED,
        })
        seen.add(word)
        added.append(word)

    WORDS.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"补录完成：新增 {len(added)} 条，跳过（已存在）{len(skipped)} 条")
    print("新增:", ", ".join(added))
    if skipped:
        print("跳过:", ", ".join(skipped))


if __name__ == "__main__":
    main()
