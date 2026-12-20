#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import csv
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA_FILE = BASE / "data" / "words.json"
LOG_FILE = BASE / "data" / "review_log.csv"

# 艾宾浩斯复习间隔（天）
INTERVALS = [1, 2, 4, 7, 15, 30]

FIELDNAMES = ["word", "added_date", "review_count", "last_reviewed", "next_review"]


def load_words() -> list:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def load_log() -> dict:
    """读取复习记录，返回 {word: {review_count, last_reviewed, next_review}}"""
    log = {}
    if not LOG_FILE.exists():
        return log
    with open(LOG_FILE, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            log[row["word"]] = row
    return log


def save_log(log: dict):
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG_FILE, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for word, row in log.items():
            writer.writerow(row)


def compute_next_review(added_date: str, review_count: int) -> str:
    """根据添加日期和已复习次数计算下一次复习日期"""
    idx = min(review_count, len(INTERVALS) - 1)
    interval = INTERVALS[idx]
    added = datetime.strptime(added_date, "%Y-%m-%d")
    return (added + timedelta(days=interval)).strftime("%Y-%m-%d")


def get_due_words() -> list:
    words = load_words()
    log = load_log()
    today = datetime.now().strftime("%Y-%m-%d")
    due = []
    for w in words:
        name = w["word"]
        added = w.get("added_date", datetime.now().strftime("%Y-%m-%d"))
        entry = log.get(name)
        if entry:
            review_count = int(entry.get("review_count", 0))
            next_rev = entry.get("next_review", today)
        else:
            review_count = 0
            next_rev = compute_next_review(added, 0)
            entry = {
                "word": name,
                "added_date": added,
                "review_count": 0,
                "last_reviewed": "",
                "next_review": next_rev,
            }
            log[name] = entry

        if next_rev <= today and review_count < len(INTERVALS):
            due.append({**w, "review_count": review_count, "next_review": next_rev})
    return due, log


def mark_reviewed(word: str):
    words = load_words()
    log = load_log()
    today = datetime.now().strftime("%Y-%m-%d")
    entry = log.get(word)
    if not entry:
        # 找到该单词的 added_date
        w = next((x for x in words if x["word"] == word), None)
        added = w.get("added_date", today) if w else today
        entry = {
            "word": word,
            "added_date": added,
            "review_count": 0,
            "last_reviewed": "",
            "next_review": today,
        }
        log[word] = entry

    review_count = int(entry.get("review_count", 0)) + 1
    if review_count >= len(INTERVALS):
        entry["next_review"] = "DONE"
        entry["review_count"] = review_count
        print(f"[完成] '{word}' 已完成所有复习周期！")
    else:
        added = entry["added_date"]
        next_rev = datetime.now() + timedelta(days=INTERVALS[review_count])
        entry["next_review"] = next_rev.strftime("%Y-%m-%d")
        entry["review_count"] = review_count
        print(f"[已标记] '{word}' 下次复习: {entry['next_review']}")

    entry["last_reviewed"] = today
    log[word] = entry
    save_log(log)


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--mark":
        mark_reviewed(sys.argv[2])
        return

    due, _ = get_due_words()
    if not due:
        print("今天没有需要复习的单词，继续学习新词吧！")
        return

    if "--due" in sys.argv:
        for w in due:
            print(w["word"])
        return

    print("=" * 55)
    print("  今日复习清单 (艾宾浩斯曲线)")
    print("=" * 55)
    for i, w in enumerate(due, 1):
        print(f"\n{i}. {w['word']}  [{w.get('pos', '?')}]")
        print(f"   释义: {w.get('meaning', '?')}")
        print(f"   原句: {w.get('example', '?')}")
        print(f"   已复习: {w['review_count']} 次, 原定: {w['next_review']}")
    print("\n" + "=" * 55)
    print(f"共 {len(due)} 个单词待复习。")
    print("复习完后用 --mark <word> 标记完成。")
    print("=" * 55)


if __name__ == "__main__":
    main()
