# -*- coding: utf-8 -*-
"""提取 10/9 章节的词汇条目，排除同根词族拓展区的条目"""
import re
from pathlib import Path

VOCAB = Path(r"d:/English_learn/notes/其它图书笔记/vocabulary.md")
lines = VOCAB.read_text(encoding="utf-8").split("\n")

# 10/9 章节范围
start = end = None
for i, line in enumerate(lines):
    if line.startswith("## 2026-10-09"):
        start = i
    elif start is not None and line.startswith("## 2026-10-12"):
        end = i
        break

in_family = False
entries = []
excluded = []

for i in range(start, end):
    line = lines[i]
    if line.startswith("### 同根词族拓展"):
        in_family = True
        continue
    if in_family and (line.startswith("### 例句") or line.startswith("## ")):
        in_family = False

    m = re.match(r"^#### (.+)$", line)
    if not m:
        continue
    name = m.group(1).strip()

    # 看下面的原句字段，判断是否为"同根拓展/非原文"
    orig = None
    for j in range(i + 1, min(i + 8, len(lines))):
        oj = re.match(r"^- \*\*原句:\*\*\s*(.+)$", lines[j])
        if oj:
            orig = oj.group(1)
            break

    is_family_note = orig and ("同根拓展" in orig or "非原文" in orig)

    if in_family or is_family_note:
        excluded.append(name)
    else:
        entries.append(name)

# 去掉同根拓展区的表格说明标题
excluded = [e for e in excluded if "同根词族" not in e]

print(f"10/9 正文例句词汇（{len(entries)} 个）：\n")
print(", ".join(entries))
print(f"\n\n排除的同根拓展条目（{len(excluded)} 个）：\n")
print(", ".join(excluded))
