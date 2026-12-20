#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
review_reminder.py - 复习提醒脚本（当天首次提问时调用）

功能：
  1. 从 words.json 提取单词（added_date 字段），从 grammar.md 日期分组提取语法条目
  2. 依据艾宾浩斯遗忘曲线（1, 2, 4, 7, 15, 30 天）判定哪些条目今天该复习
  3. 积压合并：如果某条目应昨天复习但今天才问，只输出到期日 <= 今天的条目，
     但不把更早的积压条目全堆上来（只取最近一个过期周期）
  4. 输出后自动标记为已复习，推进到下一个间隔（默认用户已复习）
  5. 语法句子过长，输出 md 文档中的锚点链接（可点击跳转），不输出全文

用法：
    python scripts/review_reminder.py              # 查看并输出今日复习提醒（输出后自动标记已复习）
    python scripts/review_reminder.py --check      # 仅查看，不标记（预览模式）
    python scripts/review_reminder.py --mark-only  # 仅标记到期条目为已复习，不输出

复习记录文件：data/review_log.csv
字段：item_key, item_type, added_date, review_count, last_reviewed, next_review, last_output_date
  - item_key: 单词名 或 "grammar:例句X"
  - item_type: word / grammar
  - last_output_date: 上次输出提醒的日期（用于"当天首次提问"判定）
"""

import csv
import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
BOOKS_FILE = BASE / "data" / "books.json"
WORDS_FILE = BASE / "data" / "words.json"
GRAMMAR_FILE = BASE / "notes" / "grammar.md"
LOG_FILE = BASE / "data" / "review_log.csv"

# 艾宾浩斯复习间隔（天）
INTERVALS = [1, 2, 4, 7, 15, 30]


def get_default_book() -> str:
    if BOOKS_FILE.exists():
        try:
            return json.load(open(BOOKS_FILE, encoding="utf-8")).get("default_book", "lkd")
        except Exception:
            pass
    return "lkd"

FIELDNAMES = ["item_key", "item_type", "added_date", "review_count",
              "last_reviewed", "next_review", "last_output_date"]


def today_str() -> str:
    return datetime.now().strftime("%Y-%m-%d")


def load_words() -> list:
    """从 words.json 加载单词条目，返回 [{key, type, added_date, ...}]"""
    if not WORDS_FILE.exists():
        return []
    with open(WORDS_FILE, "r", encoding="utf-8") as f:
        words = json.load(f)
    result = []
    for w in words:
        result.append({
            "key": w["word"],
            "type": "word",
            "added_date": w.get("added_date", today_str()),
            "word": w["word"],
            "pos": w.get("pos", ""),
            "meaning": w.get("meaning", ""),
            "example": w.get("example", ""),
            "book": w.get("book", "lkd"),
            "chapter": w.get("chapter", ""),
        })
    return result


def load_grammar_entries() -> list:
    """从 grammar.md 解析语法条目，返回 [{key, type, added_date, title}]
    
    条目格式：### 例句 X
    日期分组：## YYYY-MM-DD（条目归属其上方的最近日期标题）
    """
    if not GRAMMAR_FILE.exists():
        return []
    content = GRAMMAR_FILE.read_text(encoding="utf-8")
    lines = content.splitlines()

    entries = []
    current_date = ""
    example_pattern = re.compile(r"^###\s+(例句\d+)")
    date_pattern = re.compile(r"^##\s+(\d{4}-\d{2}-\d{2})")
    sentence_pattern = re.compile(r'\*\*原句:?\*\*\s*["\']?(.+?)["\']?\s*$')

    for line in lines:
        m_date = date_pattern.match(line)
        if m_date:
            current_date = m_date.group(1)
            continue
        m_ex = example_pattern.match(line)
        if m_ex:
            title = m_ex.group(1).strip()  # "例句1"（无空格）
            key = f"grammar:{title}"
            entries.append({
                "key": key,
                "type": "grammar",
                "added_date": current_date or today_str(),
                "title": title,
            })
    return entries


def load_log() -> dict:
    """读取复习记录，返回 {item_key: {row}}"""
    log = {}
    if not LOG_FILE.exists():
        return log
    with open(LOG_FILE, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            log[row["item_key"]] = row
    return log


def save_log(log: dict):
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG_FILE, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for key, row in log.items():
            writer.writerow(row)


def compute_next_review(last_date: str, review_count: int) -> str:
    """根据上次复习日期和已复习次数计算下一次复习日期"""
    idx = min(review_count, len(INTERVALS) - 1)
    interval = INTERVALS[idx]
    base = datetime.strptime(last_date, "%Y-%m-%d")
    return (base + timedelta(days=interval)).strftime("%Y-%m-%d")


def get_valid_word_keys() -> set:
    """返回 words.json 中真实存在的单词 key 集合（用于校验复习日志，排除脏数据）"""
    return {w["word"] for w in load_words()}


def get_valid_grammar_keys() -> set:
    """返回 grammar.md 中真实存在的语法条目 key 集合（用于校验复习日志）"""
    return {e["key"] for e in load_grammar_entries()}


def get_book_notes_file(book_id: str) -> str:
    """返回某本书的笔记文件路径（相对 BASE），默认 LKD 主笔记。"""
    try:
        books = json.load(open(BOOKS_FILE, encoding="utf-8")).get("books", {})
    except Exception:
        books = {}
    return books.get(book_id, {}).get("notes_file", "notes/vocabulary.md")


def get_all_entries(book_id: str = None) -> list:
    """合并单词和语法条目（仅返回真实存在的学习条目，排除测试/脏数据）

    校验规则：
      - word 类型：key 必须存在于 words.json
      - grammar 类型：key 必须存在于 grammar.md 解析出的例句集合
    不匹配的条目不会进入复习清单，即使 review_log.csv 中残留脏数据也不会被输出。

    book_id 为空时返回所有书的条目（单词按 book 字段归属各自的笔记文件）；
    book_id 非空时仅返回该书条目。每条单词会附上 notes_file 字段，
    供 generate_review_md 生成正确跳转链接。语法条目不按书过滤。
    """
    words = load_words()
    grammars = load_grammar_entries()
    valid_word = {w["word"] for w in words}
    valid_grammar = {g["key"] for g in grammars}
    words = [w for w in words if w["word"] in valid_word]
    grammars = [g for g in grammars if g["key"] in valid_grammar]
    # 为每条单词附上所属书的笔记文件路径
    for w in words:
        w["notes_file"] = get_book_notes_file(w.get("book", "lkd"))
    if book_id:
        words = [w for w in words if w.get("book", "lkd") == book_id]
    return words + grammars


def get_due_items(log: dict, today: str, book_id: str = None) -> tuple:
    """判定哪些条目今天该复习，返回 (due_items, updated_log)
    
    积压合并策略：
    - 如果 next_review <= today 且未完成全部周期，则为到期
    - 输出所有到期条目（不限制积压数量），因为用户要求"只取最近过期日"
      → 实际上每个条目独立计算，不会因多天未复习而堆积多个周期
      → 每个条目只会有一个 next_review 日期，到期就输出一次，输出后推进

    book_id 非空时，仅计算该书的复习项。
    """
    entries = get_all_entries(book_id)
    due = []
    today_dt = datetime.strptime(today, "%Y-%m-%d")

    # 真实存在的学习条目的 key 集合（双重保险：即使 review_log.csv 残留脏数据也跳过）
    valid_keys = {e["key"] for e in entries}

    # 清理 review_log.csv 中已不存在的脏条目（不写入 updated_log）
    cleaned_log = {k: v for k, v in log.items() if k in valid_keys}

    for entry in entries:
        key = entry["key"]
        added = entry["added_date"]
        record = log.get(key)

        if record:
            review_count = int(record.get("review_count", 0))
            next_review = record.get("next_review", today)
            if next_review == "DONE":
                continue
        else:
            # 首次：从添加日期算第一个间隔
            review_count = 0
            next_review = compute_next_review(added, 0)
            record = {
                "item_key": key,
                "item_type": entry["type"],
                "added_date": added,
                "review_count": 0,
                "last_reviewed": "",
                "next_review": next_review,
                "last_output_date": "",
            }
            log[key] = record

        # 判定是否到期
        try:
            next_dt = datetime.strptime(next_review, "%Y-%m-%d")
        except ValueError:
            continue

        if next_dt <= today_dt and review_count < len(INTERVALS):
            entry["review_count"] = review_count
            entry["next_review"] = next_review
            due.append(entry)

    # 把循环中为新条目创建的 record 并入 cleaned_log
    # （cleaned_log 在循环前从旧 log 过滤得到，不含新 key，
    #  否则 main 拿到的 log 缺新 key，mark_as_reviewed 会 KeyError）
    for k, v in log.items():
        if k not in cleaned_log:
            cleaned_log[k] = v

    return due, cleaned_log


def mark_as_reviewed(due_items: list, log: dict, today: str):
    """将输出的条目标记为已复习，推进到下一个间隔"""
    for item in due_items:
        key = item["key"]
        record = log[key]
        review_count = int(record.get("review_count", 0)) + 1

        if review_count >= len(INTERVALS):
            record["next_review"] = "DONE"
            record["review_count"] = review_count
        else:
            record["next_review"] = compute_next_review(today, review_count)
            record["review_count"] = review_count

        record["last_reviewed"] = today
        record["last_output_date"] = today
        log[key] = record
    save_log(log)


def generate_review_md(due_items: list) -> Path:
    """生成临时复习清单 Markdown 文件，返回文件路径。
    
    文件内的链接用相对路径（相对于项目根目录），在 VSCode Markdown 预览中可点击跳转。
    """
    if not due_items:
        return None

    REVIEW_MD = BASE / "notes" / "review_today.md"
    words = [item for item in due_items if item["type"] == "word"]
    grammars = [item for item in due_items if item["type"] == "grammar"]

    lines = []
    lines.append("# 今日复习提醒（艾宾浩斯遗忘曲线）")
    lines.append("")

    if words:
        lines.append(f"## 单词（{len(words)} 个）")
        lines.append("")
        for i, w in enumerate(words, 1):
            word = w["word"]
            anchor = word.lower()
            notes_file = w.get("notes_file", "vocabulary.md")
            lines.append(f"{i}. [{word}]({notes_file}#{anchor})")
        lines.append("")

    if grammars:
        lines.append(f"## 语法句子（{len(grammars)} 个）")
        lines.append("")
        for i, g in enumerate(grammars, 1):
            title = g["title"]
            anchor = title.lower()
            lines.append(f"{i}. [{title}](grammar.md#{anchor})")
        lines.append("")

    lines.append("---")
    lines.append(f"共 {len(due_items)} 项待复习（单词 {len(words)} + 语法 {len(grammars)}）。")

    REVIEW_MD.write_text("\n".join(lines), encoding="utf-8")
    return REVIEW_MD


def check_first_query_today(log: dict, today: str) -> bool:
    """判断今天是否已经输出过复习提醒（当天首次提问判定）
    
    返回 True 表示今天尚未输出过（应该输出），False 表示今天已输出过。
    """
    for record in log.values():
        if record.get("last_output_date") == today:
            return False
    return True


def main():
    today = today_str()
    log = load_log()

    # 预览模式：仅查看，不标记
    check_only = "--check" in sys.argv
    mark_only = "--mark-only" in sys.argv

    # 指定书籍：--book lkd
    book_id = None
    for a in sys.argv[1:]:
        if a.startswith("--book"):
            if "=" in a:
                book_id = a.split("=", 1)[1]
            else:
                idx = sys.argv.index(a)
                if idx + 1 < len(sys.argv):
                    book_id = sys.argv[idx + 1]
    if book_id is None:
        book_id = None  # None = 复习所有书（含外部资料 other），避免外部词被漏掉

    due, log = get_due_items(log, today, book_id)

    if mark_only:
        if due:
            mark_as_reviewed(due, log, today)
            print(f"[已标记] {len(due)} 项条目已推进到下一个复习周期。")
        else:
            print("没有到期条目需要标记。")
        return

    if not due:
        # 即使没有到期项，也要把清理后的日志（剔除脏数据）写回
        save_log(log)
        print("今天没有需要复习的内容，继续学习新内容吧！")
        return

    # 生成复习清单 Markdown 文件
    review_md = generate_review_md(due)
    print(f"[复习清单已生成] {review_md}")
    print(f"  在 VSCode 中打开此文件（Ctrl+Shift+V 预览），点击链接可跳转到笔记具体位置。")
    print(f"  共 {len(due)} 项待复习。")

    if check_only:
        print("[预览模式] 未标记已复习。")
        return

    # 正常模式：自动标记为已复习
    mark_as_reviewed(due, log, today)
    print(f"[已标记] {len(due)} 项已推进到下一个复习周期。")


if __name__ == "__main__":
    main()
