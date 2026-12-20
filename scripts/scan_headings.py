#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""扫描索引中潜在的小节标题（短、无句末标点、首字母大写、像短语）。"""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
INDEX = BASE / "data" / "pdf_index" / "lkd_index.json"


def is_likely_heading(t: str) -> bool:
    t = t.strip()
    if not t:
        return False
    if len(t) > 60:
        return False
    # 句末不应有标点（标题一般不带句号/问号/冒号等）
    if t[-1] in '.?!";:,':
        return False
    # 首字母应大写（标题风格）
    if not t[0].isupper():
        return False
    # 不应是完整句子（标题通常无谓语动词或很短）
    # 排除含多个句子的情况
    if t.count('.') > 0:
        return False
    return True


def main():
    d = json.load(open(INDEX, encoding="utf-8"))
    s = d["sentences"]
    ch = "Ch.3"
    ch3 = [x for x in s if x["chapter"] == ch]
    print(f"Ch.3 句子数: {len(ch3)}")
    print("潜在标题句（前 40 个）:")
    cnt = 0
    for x in ch3:
        if is_likely_heading(x["text"]):
            print(f"  p.{x['page']:>3} | {x['text'].strip()}")
            cnt += 1
            if cnt >= 40:
                break
    print(f"共找到 {cnt}+ 个候选")


if __name__ == "__main__":
    main()
