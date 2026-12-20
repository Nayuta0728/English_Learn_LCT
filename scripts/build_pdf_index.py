#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
构建 PDF 文本索引（按"书"为单位，每本书一个独立索引文件）。

用法:
    python scripts/build_pdf_index.py                 # 构建 default_book（lkd）
    python scripts/build_pdf_index.py --book lkd      # 指定书
    python scripts/build_pdf_index.py --book <id> --force   # 强制重建
    python scripts/build_pdf_index.py --info          # 列出所有已登记的书及其索引状态
    python scripts/build_pdf_index.py --book <id> --info

索引输出: data/pdf_index/<book_id>_index.json
书籍登记: data/books.json
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
BOOKS_FILE = BASE / "data" / "books.json"
INDEX_DIR = BASE / "data" / "pdf_index"
INDEX_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# 书籍注册表
# ---------------------------------------------------------------------------
def load_books() -> dict:
    if not BOOKS_FILE.exists():
        print(f"[错误] 书籍注册表不存在: {BOOKS_FILE}")
        print("       请先创建 data/books.json，登记你的书籍。")
        sys.exit(1)
    return json.load(open(BOOKS_FILE, encoding="utf-8"))


def get_book(book_id: str) -> dict:
    books = load_books()
    default = books.get("default_book", "lkd")
    bid = book_id or default
    if bid not in books.get("books", {}):
        print(f"[错误] 未登记的书: '{bid}'")
        print(f"       已登记: {', '.join(books.get('books', {}).keys())}")
        sys.exit(1)
    return books["books"][bid]


def index_path(book_id: str) -> Path:
    return INDEX_DIR / f"{book_id}_index.json"


# ---------------------------------------------------------------------------
# 提取 PDF 文本
# ---------------------------------------------------------------------------
def extract_text(pdf_path: Path) -> str:
    try:
        import pypdf
        reader = pypdf.PdfReader(str(pdf_path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    except ImportError:
        pass
    try:
        result = subprocess.run(
            ["pdftotext", "-layout", str(pdf_path), "-"],
            capture_output=True, text=True, check=True,
        )
        return result.stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("[错误] 需要 pypdf 或 pdftotext 才能提取 PDF 文本。")
        sys.exit(1)


def clean_text(raw: str, page_offset: int):
    """清洗原始文本，返回 (正文列表, 标题列表)。

    每页以 \f 分隔；通过 page_offset 把"文件第 n 页"换算成"印刷页码"。
    """
    body = []
    headings = []
    for i, page_block in enumerate(raw.split("\f")):
        printed_page = i + 1 + page_offset
        lines = page_block.splitlines()
        for line in lines:
            ls = line.strip()
            if not ls:
                continue
            if is_heading_line(ls):
                headings.append({"page": printed_page, "text": ls})
            else:
                body.append({"page": printed_page, "text": ls})
    return body, headings


def is_heading_line(line: str) -> bool:
    """判断一行是否为小节标题（短短语、无句末标点、首字母大写）。"""
    if not line:
        return False
    # 结尾不能是句号/问号/感叹号/冒号/逗号等标点（短标题特征）
    if line[-1] in ".?!,:;":
        return False
    # 以大写字母开头的单词开头
    if not re.match(r"^[A-Z][A-Za-z]", line):
        return False
    # 长度限制：3 ~ 70 字符
    if not (3 <= len(line) <= 70):
        return False
    # 不能包含典型句子标点（说明是句子而非标题）
    if re.search(r"[.;]", line):
        return False
    return True


# ---------------------------------------------------------------------------
# 章节判定
# ---------------------------------------------------------------------------
def determine_chapter(page: int, chapter_map: dict) -> str:
    """根据印刷页在 chapter_map 内区间，返回章节号；否则为 unknown。"""
    if not chapter_map:
        return "unknown"
    for ch, (start, end) in chapter_map.items():
        if start <= page <= end:
            return ch
    return "unknown"


# ---------------------------------------------------------------------------
# 构建索引
# ---------------------------------------------------------------------------
def build_index(book: dict, force: bool = False):
    bid = book["id"]
    out = index_path(bid)
    pdf_path = BASE / book["pdf_path"]

    if not pdf_path.exists():
        print(f"[错误] PDF 不存在: {pdf_path}")
        print("       请确认 books.json 中 pdf_path 是否正确，或将 PDF 放到该路径。")
        sys.exit(1)

    # md5 变化检测，避免重复构建
    md5 = hashlib.md5(pdf_path.read_bytes()).hexdigest()
    if out.exists() and not force:
        existing = json.load(open(out, encoding="utf-8"))
        if existing.get("pdf_md5") == md5:
            print(f"[跳过] {bid} 索引已是最新 (md5 匹配)。")
            return existing

    print(f"[构建] 提取 {book['title']} 文本 ...")
    raw = extract_text(pdf_path)
    body, headings = clean_text(raw, book.get("page_offset", 0))
    chapter_map = book.get("chapter_map", {})

    sentences = []
    for item in body:
        page = item["page"]
        chapter = determine_chapter(page, chapter_map)
        for s in re.split(r"(?<=[.!?])\s+", item["text"]):
            s = s.strip()
            if s:
                sentences.append({
                    "text": s,
                    "page": page,
                    "chapter": chapter,
                    "section": "",  # 稍后回填
                })

    # 回填每条句子其之前最近的小节标题
    last_section = ""
    last_section_chapter = ""
    sections_by_chapter = {}
    for h in headings:
        sections_by_chapter.setdefault(h["page"], []).append(h["text"])

    headings_sorted = sorted(headings, key=lambda h: h["page"])
    hi = 0
    for s in sentences:
        # 找到所有 <= 当前页的标题（同章节内最近的）
        while hi < len(headings_sorted) and headings_sorted[hi]["page"] <= s["page"]:
            cur = headings_sorted[hi]
            last_section = cur["text"]
            last_section_chapter = determine_chapter(cur["page"], chapter_map)
            hi += 1
        if last_section_chapter == s["chapter"]:
            s["section"] = last_section
        else:
            s["section"] = ""

    index = {
        "book_id": bid,
        "title": book["title"],
        "pdf_md5": md5,
        "page_offset": book.get("page_offset", 0),
        "pdf_path": book["pdf_path"],
        "headings": headings,
        "sentences": sentences,
        "built_at": __import__("datetime").datetime.now().isoformat(timespec="seconds"),
    }
    json.dump(index, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"[完成] {bid} 索引: {len(sentences)} 句, {len(headings)} 标题 -> {out}")
    return index


def print_info(book_id: str = None):
    books = load_books()
    target = [book_id] if book_id else list(books.get("books", {}).keys())
    print("=" * 55)
    print("  书籍索引状态")
    print("=" * 55)
    for bid in target:
        if bid not in books["books"]:
            print(f"  [未登记] {bid}")
            continue
        b = books["books"][bid]
        ip = index_path(bid)
        if ip.exists():
            idx = json.load(open(ip, encoding="utf-8"))
            n_sent = len(idx.get("sentences", []))
            n_head = len(idx.get("headings", []))
            built = idx.get("built_at") or idx.get("build_date")
            fmt = idx.get("book_id") and "新格式" or "旧格式(兼容)"
            print(f"  [{bid}] {b['title']}")
            print(f"        PDF: {b['pdf_path']}")
            print(f"        索引: {n_sent} 句 / {n_head} 标题 [{fmt}], 构建于 {built}")
        else:
            print(f"  [{bid}] {b['title']}  — 未构建索引 (运行 build_pdf_index.py --book {bid})")
    print("=" * 55)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--book", default=None, help="书籍 id（默认用 books.json 的 default_book）")
    ap.add_argument("--force", action="store_true", help="强制重建")
    ap.add_argument("--info", action="store_true", help="查看索引状态")
    args = ap.parse_args()

    if args.info:
        print_info(args.book)
        return

    book = get_book(args.book)
    build_index(book, force=args.force)


if __name__ == "__main__":
    main()
