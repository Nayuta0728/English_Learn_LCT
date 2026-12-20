#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量 OCRmyPDF 处理：把扫描版 PDF 转成带文字层的可搜索 PDF。

用法:
    python scripts/ocrmypdf_batch.py
"""
import subprocess
import sys
from pathlib import Path

# 输入文件 -> 输出文件
BASE_IN = Path(r"D:\BaiduNetdiskDownload\英文文摘")
OUT_DIR = Path(r"D:\BaiduNetdiskDownload\英文文摘\原文_可复制版")
OUT_DIR.mkdir(parents=True, exist_ok=True)

JOBS = [
    (BASE_IN / "英语文摘2026年2月微AE578AE578.pdf",
     OUT_DIR / "英语文摘2026年2月微AE578AE578_可复制.pdf"),
    (BASE_IN / "英语文摘2026年3月微AE578AE578.pdf",
     OUT_DIR / "英语文摘2026年3月微AE578AE578_可复制.pdf"),
]


def run_one(in_pdf: Path, out_pdf: Path):
    if not in_pdf.exists():
        print(f"[错误] 输入文件不存在: {in_pdf}")
        return False
    cmd = [
        "ocrmypdf",
        "-l", "chi_sim+eng",
        "--force-ocr",
        "--pdf-renderer", "sandwich",
        "--jobs", "2",
        str(in_pdf),
        str(out_pdf),
    ]
    print(f"[开始] {in_pdf.name}")
    # 不捕获 stdout，让进度直接显示
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        # ocrmypdf 经常把警告打到 stderr 但仍成功，看是否有输出文件判断
        if out_pdf.exists():
            print(f"[完成-有警告] {out_pdf.name}")
            return True
        print(f"[失败] {in_pdf.name}")
        print(r.stderr[-1500:])
        return False
    print(f"[完成] {out_pdf.name}")
    return True


def main():
    ok = 0
    for in_pdf, out_pdf in JOBS:
        if run_one(in_pdf, out_pdf):
            ok += 1
    print(f"\n汇总: {ok}/{len(JOBS)} 成功")


if __name__ == "__main__":
    main()
