#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""根据页码/单词，查找其所属的最近小节标题（section）。支持多本书。

用法:
    python scripts/lookup_section.py --book lkd --page 30 --chapter Ch.3
    python scripts/lookup_section.py --book lkd --word simply --chapter Ch.3
    python scripts/lookup_section.py --book lkd --fix-md
"""
import argparse
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
BOOKS_FILE = BASE / "data" / "books.json"
INDEX_DIR = BASE / "data" / "pdf_index"
VOCAB_FILE = BASE / "notes" / "vocabulary.md"
GRAMMAR_FILE = BASE / "notes" / "grammar.md"


def load_books() -> dict:
    return json.load(open(BOOKS_FILE, encoding="utf-8"))


def get_book_id(arg_book: str) -> str:
    books = load_books()
    return arg_book or books.get("default_book", "lkd")


def load_index(book_id: str) -> dict:
    ip = INDEX_DIR / f"{book_id}_index.json"
    if not ip.exists():
        print(f"[错误] 书 '{book_id}' 索引不存在，请先运行: python scripts/build_pdf_index.py --book {book_id}")
        sys.exit(1)
    return json.load(open(ip, encoding="utf-8"))


def section_for_page(chapter: str, page: int, index) -> str:
    """返回该章节该页码最近的小节标题（向前查找同页或上一页的 section）。"""
    sents = index.get("sentences", [])
    best = ""
    for s in sents:
        if s.get("chapter") != chapter:
            continue
        if s.get("page", 0) <= page and s.get("section"):
            best = s["section"]
    return best


def section_for_word(word: str, chapter: str, index) -> tuple:
    """返回单词首次出现句子的页码与 section。"""
    wp = re.compile(r"\b" + re.escape(word.strip().lower()) + r"\b", re.IGNORECASE)
    for s in index["sentences"]:
        if chapter and s.get("chapter") != chapter:
            continue
        if wp.search(s["text"]):
            return s["page"], s.get("section", "")
    return None, ""


def fix_md(md_path: Path, index):
    """回填 md 笔记中所有条目的小标题。

    优先策略：用条目原句中的首个实质词在索引定位真实句子的 section
    （索引每条句子已自带其之前最近的小节标题，最可靠）。
    回退策略：仅按页码向前查找最近 section。
    """
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    out = []
    cur_chapter = ""
    cur_page = None
    cur_sentence = ""
    i = 0
    changed = 0
    while i < len(lines):
        line = lines[i]
        # 解析 出处 行，提取章节和页码
        m = re.search(r"Chapter (\d+).*?p\.(\d+)", line)
        if m:
            cur_chapter = f"Ch.{m.group(1)}"
            cur_page = int(m.group(2))
        # 解析 原句 行，提取英文原句（用于精确定位 section）
        sm = re.search(r"-\s*\*\*原句:\*\*\s*\"(.+?)\"", line)
        if sm:
            cur_sentence = sm.group(1)
        # 若遇到 小标题 行，回填
        if line.strip().startswith("- **小标题:**"):
            sec = ""
            if cur_sentence:
                # 取原句前 4 个词作为匹配锚（足够唯一）
                words = re.findall(r"[A-Za-z']+", cur_sentence)[:4]
                anchor = " ".join(words)
                _, sec_w = section_for_word(anchor, cur_chapter, index)
                sec = sec_w
            if not sec and cur_chapter and cur_page:
                sec = section_for_page(cur_chapter, cur_page, index)
            if sec:
                new_line = f"- **小标题:** {sec}"
                if new_line != line.strip():
                    changed += 1
                out.append(new_line)
                i += 1
                continue
        out.append(line)
        i += 1
    md_path.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"[完成] {md_path.name} 回填 {changed} 处小标题")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--book", default=None, help="书籍 id")
    ap.add_argument("--page", type=int)
    ap.add_argument("--chapter", default="Ch.3")
    ap.add_argument("--word")
    ap.add_argument("--fix-md", action="store_true")
    args = ap.parse_args()
    book_id = get_book_id(args.book)
    index = load_index(book_id)

    if args.fix_md:
        fix_md(VOCAB_FILE, index)
        fix_md(GRAMMAR_FILE, index)
        return

    if args.word:
        page, sec = section_for_word(args.word, args.chapter, index)
        print(f"book={book_id} word={args.word} chapter={args.chapter} -> page={page} section='{sec}'")
        return

    if args.page:
        sec = section_for_page(args.chapter, args.page, index)
        print(f"book={book_id} chapter={args.chapter} page={args.page} -> section='{sec}'")


if __name__ == "__main__":
    main()
