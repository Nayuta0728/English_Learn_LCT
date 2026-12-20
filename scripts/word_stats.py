#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
import os
import sys
from collections import Counter
from pathlib import Path

# 定位单词库路径（相对于本脚本的上两级目录）
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "words.json"


def load_words(path: Path) -> list:
    if not path.exists():
        print(f"[警告] 单词库不存在: {path}")
        print("       请先在 data/words.json 中添加单词，或运行 extract-vocab skill。")
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def count_by_first_letter(words: list) -> Counter:
    return Counter(w["word"][0].upper() for w in words if w.get("word"))


def count_by_pos(words: list) -> Counter:
    return Counter(w.get("pos", "unknown") for w in words)


def count_by_difficulty(words: list) -> Counter:
    return Counter(w.get("difficulty", "unrated") for w in words)


def count_by_chapter(words: list) -> Counter:
    return Counter(w.get("chapter", "unknown") for w in words)


def print_report(words: list):
    print("=" * 50)
    print("  English Learn - 单词统计报告")
    print("=" * 50)
    print(f"\n总单词数: {len(words)}\n")

    print("-" * 50)
    print("按首字母分布:")
    for letter, n in sorted(count_by_first_letter(words).items()):
        bar = "#" * n
        print(f"  {letter}: {n:>3}  {bar}")

    print("\n" + "-" * 50)
    print("按词性分布:")
    for pos, n in count_by_pos(words).most_common():
        print(f"  {pos:<12}: {n}")

    print("\n" + "-" * 50)
    print("按难度分布:")
    for diff, n in count_by_difficulty(words).most_common():
        print(f"  {diff:<12}: {n}")

    print("\n" + "-" * 50)
    print("按章节分布:")
    for ch, n in sorted(count_by_chapter(words).items()):
        print(f"  {ch:<20}: {n}")

    print("\n" + "=" * 50)


def main():
    words = load_words(DATA_FILE)
    if not words:
        sys.exit(0)

    if "--json" in sys.argv:
        report = {
            "total": len(words),
            "by_first_letter": dict(count_by_first_letter(words)),
            "by_pos": dict(count_by_pos(words)),
            "by_difficulty": dict(count_by_difficulty(words)),
            "by_chapter": dict(count_by_chapter(words)),
        }
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print_report(words)


if __name__ == "__main__":
    main()
