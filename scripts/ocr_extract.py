#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
扫描版 PDF OCR 提取英文文本。

用法:
    # 先小批量测试 2 页
    python scripts/ocr_extract.py "D:/path/to.pdf" --pages 1-2 --out test/sample.txt

    # 全本提取
    python scripts/ocr_extract.py "D:/path/to.pdf" --out test/full.txt

    # 指定 tesseract 路径
    python scripts/ocr_extract.py "D:/path/to.pdf" --tesseract "D:/Tesseract/tesseract.exe"
"""
import argparse
import re
import sys
from pathlib import Path

import pymupdf          # PyMuPDF，渲染 PDF 页为图片
import pytesseract      # 调用 tesseract OCR
from PIL import Image   # pymupdf 返回 pixmap，转成 PIL 给 pytesseract

# 判断一行是否"以英文为主"
# - 至少 4 个连续英文字母（含常见撇号/连字符）
# - 非英文符号（CJK、片假名、特殊框线字符等）占比 < 30%
_CJK_RE = re.compile(r"[\u3000-\u9fff\uff00-\uffef\u3040-\u30ff]")
_ENGLISH_WORD_RE = re.compile(r"[A-Za-z]{4,}")
# OCR 乱码行常见的大量孤立符号：§ ¢ © etc.
_JUNK_RE = re.compile(r"[§¢©®™¶°·|`~^*+=_]")
# 单字符行（孤立标点、装饰符）
_SHORT_JUNK_RE = re.compile(r"^[\s\W]*$")


def is_english_line(line: str) -> bool:
    """启发式判断该行是否值得保留为英文正文。

    判定标准（同时满足）：
    1. 不含 CJK 区段字符
    2. 常规英文字符占比 ≥ 85%
    3. 至少 4 个连续英文单词（每个 ≥ 2 字母），总字母字符 ≥ 25
       —— 用更高的门槛区分"英文句子"和"中文乱码里夹的英文短语"
    """
    s = line.strip()
    if not s or len(s) < 8:   # 至少 8 字符才有可能是英文句段
        return False
    if _SHORT_JUNK_RE.match(s):
        return False
    if _CJK_RE.search(s):
        return False

    keep_re = re.compile(r"[A-Za-z0-9 .,;:!?\"'()\-/]")
    n_keep = len(keep_re.findall(s))
    if n_keep / len(s) < 0.85:
        return False

    words = re.findall(r"[A-Za-z]{2,}", s)
    if len(words) < 4:
        return False
    total_word_chars = sum(len(w) for w in words)
    if total_word_chars < 25:
        return False
    return True


def filter_english(text: str) -> str:
    """逐行过滤，保留英文行，合并相邻空行。"""
    out_lines = []
    prev_blank = False
    for line in text.splitlines():
        if is_english_line(line):
            out_lines.append(line)
            prev_blank = False
        else:
            # 被丢弃的行 -> 视作段落分隔（最多留一个空行）
            if not prev_blank and out_lines and out_lines[-1] != "":
                out_lines.append("")
                prev_blank = True
    # 末尾去空
    while out_lines and out_lines[-1] == "":
        out_lines.pop()
    return "\n".join(out_lines)

# Windows 默认路径，可通过参数覆盖
DEFAULT_TESSERACT = r"D:\Tesseract\tesseract.exe"


def parse_page_range(spec: str, total: int):
    """解析 '1-3,5,7-9' 这种页码范围，返回 1-based 页码列表。"""
    if not spec:
        return list(range(1, total + 1))
    pages = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-", 1)
            pages.extend(range(int(a), int(b) + 1))
        else:
            pages.append(int(part))
    return [p for p in pages if 1 <= p <= total]


def ocr_pdf(pdf_path: Path, page_list, tess_path: str, dpi: int = 300):
    """逐页渲染 -> OCR，yield (page_no, text)。"""
    pytesseract.pytesseract.tesseract_cmd = tess_path
    doc = pymupdf.open(str(pdf_path))
    total = len(doc)
    for i, p in enumerate(page_list, 1):
        page = doc[p - 1]
        # 渲染为高分辨率图片，OCR 对分辨率敏感，300dpi 是常用平衡点
        zoom = dpi / 72  # pymupdf 默认 72dpi
        mat = pymupdf.Matrix(zoom, zoom)
        pix = page.get_pixmap(matrix=mat, alpha=False)
        # pixmap -> PIL Image
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        # OCR，指定英文
        text = pytesseract.image_to_string(img, lang="eng")
        print(f"[{i}/{len(page_list)}] p.{p}: {len(text)} chars", file=sys.stderr)
        yield p, text
    doc.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf", help="PDF 文件路径")
    ap.add_argument("--out", required=True, help="输出 txt 路径")
    ap.add_argument("--pages", default="", help="页码范围，如 1-2 或 1-3,5；不填=全本")
    ap.add_argument("--tesseract", default=DEFAULT_TESSERACT, help="tesseract.exe 路径")
    ap.add_argument("--dpi", type=int, default=300, help="渲染分辨率，默认 300")
    ap.add_argument("--english-only", action="store_true", help="只保留英文行（过滤中文乱码/装饰）")
    args = ap.parse_args()

    pdf_path = Path(args.pdf)
    if not pdf_path.exists():
        print(f"[错误] PDF 不存在: {pdf_path}")
        sys.exit(1)

    tess_path = args.tesseract
    if not Path(tess_path).exists():
        print(f"[错误] tesseract.exe 不存在: {tess_path}")
        sys.exit(1)

    # 确认 tesseract 能跑 + 英文数据存在
    import subprocess
    try:
        r = subprocess.run([tess_path, "--version"], capture_output=True, text=True)
        print(f"[Tesseract] {r.stdout.strip().splitlines()[0]}")
        r2 = subprocess.run([tess_path, "--list-langs"], capture_output=True, text=True)
        if "eng" not in r2.stdout:
            print(f"[错误] 未找到 eng 语言数据，输出:\n{r2.stdout}")
            sys.exit(1)
        print(f"[Tesseract] 语言可用: eng")
    except Exception as e:
        print(f"[错误] tesseract 调用失败: {e}")
        sys.exit(1)

    # 取页码
    doc = pymupdf.open(str(pdf_path))
    total = len(doc)
    doc.close()
    page_list = parse_page_range(args.pages, total)
    print(f"[开始] PDF {pdf_path.name}, 共 {total} 页, 本次 OCR {len(page_list)} 页")

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with out_path.open("w", encoding="utf-8") as f:
        for page_no, text in ocr_pdf(pdf_path, page_list, tess_path, args.dpi):
            if args.english_only:
                text = filter_english(text)
            f.write(f"\n\n===== Page {page_no} =====\n\n")
            f.write(text)

    print(f"[完成] 输出: {out_path}")


if __name__ == "__main__":
    main()
