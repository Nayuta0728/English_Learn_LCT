#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
句子/单词检索工具（按"书"为单位）。

用法:
    python scripts/sentence_lookup.py "句子" --book [--normalize]
    python scripts/sentence_lookup.py "word" --book --word [--chapter Ch.X]
    python scripts/sentence_lookup.py "句子" --book --sentence    # 仅查书中位置（不查重）

输出:
    第 1 行: 笔记查重结果   -> NOT_FOUND | FOUND_IN_GRAMMAR|Ch.X | FOUND_IN_VOCAB | FOUND_IN_WORDS|Ch.X
    第 2 行: 书中检索结果   -> NOT_IN_BOOK | FOUND_IN_BOOK|页码|章节|原文 | FOUND_IN_BOOK_NO_CHAPTER|页码|原文

说明: --book 省略时默认使用 books.json 的 default_book。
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
WORDS_FILE = BASE / "data" / "words.json"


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


def normalize(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^A-Za-z0-9 ]", "", s.lower())).strip()


def find_in_book(query: str, index: dict, word_mode: bool = False, chapter: str = None) -> str:
    """在索引中检索句子或单词。返回文本结果行。"""
    q = query.strip()
    if word_mode:
        wp = re.compile(r"\b" + re.escape(q.lower()) + r"\b")
        for s in index["sentences"]:
            if chapter and s.get("chapter") != chapter:
                continue
            if wp.search(s["text"]):
                ch = s.get("chapter", "unknown")
                return f"FOUND_IN_BOOK|{s['page']}|{ch}|{s['text']}"
        return "NOT_IN_BOOK"
    else:
        nq = normalize(q)
        nlen = len(nq.split())
        best = None
        best_score = 0
        for s in index["sentences"]:
            ns = normalize(s["text"])
            if nq == ns:
                best = (s, 1.0)
                break
            ns_words = ns.split()
            if not ns_words:
                continue
            overlap = len(set(nq.split()) & set(ns_words))
            score = overlap / max(len(set(nq.split()) | set(ns_words)), 1)
            # 要求覆盖查询词的大部分
            if overlap >= max(2, int(nlen * 0.7)) and score > best_score:
                best_score = score
                best = (s, score)
        if best:
            s = best[0]
            ch = s.get("chapter", "unknown")
            return f"FOUND_IN_BOOK|{s['page']}|{ch}|{s['text']}"
        return "NOT_IN_BOOK"


def find_in_notes(query: str, book_id: str, word_mode: bool = False) -> str:
    """查重：笔记中是否已存在。单词模式只查单词库/词汇笔记，否则查语法笔记。"""
    nq = normalize(query)
    if word_mode:
        # 1) data/words.json
        if WORDS_FILE.exists():
            words = json.load(open(WORDS_FILE, encoding="utf-8"))
            for w in words:
                if w.get("word", "").lower() == query.strip().lower():
                    ch = w.get("chapter", "")
                    return f"FOUND_IN_WORDS|{ch}"
        # 2) vocabulary.md 标题
        vtext = VOCAB_FILE.read_text(encoding="utf-8") if VOCAB_FILE.exists() else ""
        for line in vtext.splitlines():
            m = re.match(r"^###\s+([A-Za-z][\w'-]*)\s*$", line.strip())
            if m and m.group(1).lower() == query.strip().lower():
                return "FOUND_IN_VOCAB"
        return "NOT_FOUND"
    else:
        if not GRAMMAR_FILE.exists():
            return "NOT_FOUND"
        gtext = GRAMMAR_FILE.read_text(encoding="utf-8")
        for line in gtext.splitlines():
            m = re.match(r"^###\s+例句", line.strip())
            if m:
                # 读取该例句块文本
                block = []
                idx = gtext.splitlines().index(line)
                for bl in gtext.splitlines()[idx:]:
                    if re.match(r"^###\s+例句", bl.strip()) and bl.strip() != line.strip():
                        break
                    block.append(bl)
                block_text = "\n".join(block)
                if normalize(query) in normalize(block_text):
                    # 提取该例句所属日期章节
                    ch_match = re.search(r"Chapter\s*(\d+)", block_text)
                    ch = f"Ch.{ch_match.group(1)}" if ch_match else ""
                    return f"FOUND_IN_GRAMMAR|{ch}"
        return "NOT_FOUND"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query", help="句子或单词")
    ap.add_argument("--book", default=None, help="书籍 id")
    ap.add_argument("--word", action="store_true", help="单词模式")
    ap.add_argument("--sentence", action="store_true", help="仅查书中位置，不查重")
    ap.add_argument("--chapter", default=None, help="限定章节（单词模式内检索）")
    ap.add_argument("--normalize", action="store_true", help="模糊匹配句子")
    args = ap.parse_args()

    book_id = get_book_id(args.book)
    index = load_index(book_id)

    # 第 1 行：笔记查重
    if not args.sentence:
        dup = find_in_notes(args.query, book_id, word_mode=args.word)
        print(dup)
    else:
        print("SKIP_DUP")

    # 第 2 行：书中检索
    res = find_in_book(args.query, index, word_mode=args.word, chapter=args.chapter)
    print(res)


if __name__ == "__main__":
    main()
