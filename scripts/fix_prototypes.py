#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修正 10/9 之后词汇笔记中非原型的条目名 + 释义行。

1. 条目名（#### 后的词）改成原型
2. 释义行去掉"（X 的复数/过去式/过去分词/现在分词/最高级/三单）"等括号注释
3. 原型行保留"用户原文 X 为 Y"的说明（记录原文形式）
"""
import re
from pathlib import Path

VOCAB = Path(r"d:/English_learn/notes/其它图书笔记/vocabulary.md")

def main():
    text = VOCAB.read_text(encoding="utf-8")
    lines = text.split("\n")

    # 找 10/9 章节起始
    start = None
    for i, line in enumerate(lines):
        if line.startswith("## 2026-10-09"):
            start = i
            break
    if start is None:
        print("未找到 10/09 章节")
        return

    changes = []
    i = start
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^#### (.+)$", line)
        if not m:
            i += 1
            continue

        entry_name = m.group(1).strip()

        # 找原型字段和原句字段
        prototype = None
        original_sentence = None
        proto_line_idx = None
        meaning_line_idx = None
        for j in range(i + 1, min(i + 8, len(lines))):
            if prototype is None:
                pj = re.match(r"^- \*\*原型:\*\*\s*(.+)$", lines[j])
                if pj:
                    proto_raw = pj.group(1).strip()
                    proto = re.sub(r"（.*", "", proto_raw).strip()
                    proto = re.sub(r"\(.*", "", proto).strip()
                    prototype = proto
                    proto_line_idx = j
            if meaning_line_idx is None:
                mj = re.match(r"^- \*\*(n\.|v\.|adj\.|adv\.|phrase|n\./v\.|v\./n\.|adj\./n\.|adj\./v\.|v\./adj\.|n\./adj\.|v\./n\./adj\.|adj\./n\./v\.).*?\*\*\s*(.+)$", lines[j])
                if mj:
                    meaning_line_idx = j
            oj = re.match(r"^- \*\*原句:\*\*\s*(.+)$", lines[j])
            if oj:
                original_sentence = oj.group(1).strip()
                break

        if not prototype:
            i += 1
            continue

        # 跳过同根拓展
        if original_sentence and "同根拓展" in original_sentence:
            i += 1
            continue

        if entry_name == prototype:
            i += 1
            continue

        # 判断是否变化形式
        is_variant = False
        en_lower = entry_name.lower()

        if entry_name[0].isupper() and prototype[0].islower():
            is_variant = True
        if entry_name.endswith("ed") and not prototype.endswith("ed"):
            is_variant = True
        if entry_name.endswith("ing") and not prototype.endswith("ing"):
            is_variant = True
        if entry_name.endswith("s") and not entry_name.endswith("ss") and not prototype.endswith("s"):
            is_variant = True
        if entry_name.endswith("ly") and not prototype.endswith("ly"):
            is_variant = True
        if entry_name.endswith("est") and not prototype.endswith("est"):
            is_variant = True
        if " " in entry_name or "-" in entry_name:
            first_part = re.split(r"[\s\-]", entry_name)[0]
            proto_first = re.split(r"[\s\-]", prototype)[0]
            if first_part.endswith("ing") and not proto_first.endswith("ing"):
                is_variant = True
            if first_part.endswith("ed") and not proto_first.endswith("ed"):
                is_variant = True

        if is_variant:
            # 1. 改标题
            old_title = lines[i]
            lines[i] = f"#### {prototype}"
            changed_title = (old_title != lines[i])

            # 2. 改释义行：去掉变化形式括号注释
            changed_meaning = False
            if meaning_line_idx is not None:
                mline = lines[meaning_line_idx]
                # 去掉 "（X 的复数）" "（X 的过去式/分词）" "（X 的现在分词）" 等
                # 也去掉 "（X 的过去式/过去分词）" "（X 为复数名词）" 等
                patterns = [
                    r"（[^（）]*的复数[^（）]*）",
                    r"（[^（）]*的过去式[^（）]*）",
                    r"（[^（）]*的过去分词[^（）]*）",
                    r"（[^（）]*的现在分词[^（）]*）",
                    r"（[^（）]*的最高级[^（）]*）",
                    r"（[^（）]*的第三人称单数[^（）]*）",
                    r"（[^（）]*为复数[^（）]*）",
                    r"（[^（）]*为过去式[^（）]*）",
                    r"（[^（）]*为过去分词[^（）]*）",
                    r"（[^（）]*为现在分词[^（）]*）",
                    r"（[^（）]*为副词[^（）]*）",
                    r"（[^（）]*为形容词[^（）]*）",
                    r"（[^（）]*为动名词[^（）]*）",
                    r"（[^（）]*为派生名词[^（）]*）",
                    r"（[^（）]*为派生形容词[^（）]*）",
                    r"（[^（）]*为最高级[^（）]*）",
                    r"（[^（）]*为复数名词[^（）]*）",
                    r"（[^（）]*用户原文[^（）]*）",
                    # "（X 的复数名词）"
                    r"（[^（）]*复数名词[^（）]*）",
                    # "= 精炼，改进" 这类
                    r"=\s*[^，。]+",
                    # "（用户原文 X 为 Y）" 已被上面覆盖
                ]
                new_mline = mline
                for pat in patterns:
                    new_mline = re.sub(pat, "", new_mline)
                # 清理多余空格和末尾标点
                new_mline = re.sub(r"\s+", " ", new_mline).strip()
                new_mline = re.sub(r"\*\*\s+", "** ", new_mline)
                # 去掉末尾多余空格
                new_mline = new_mline.rstrip()
                if new_mline != mline:
                    lines[meaning_line_idx] = new_mline
                    changed_meaning = True

            if changed_title or changed_meaning:
                changes.append({
                    "line": i + 1,
                    "old_name": entry_name,
                    "new_name": prototype,
                    "title_changed": changed_title,
                    "meaning_changed": changed_meaning,
                })

        i += 1

    # 写回
    new_text = "\n".join(lines)
    VOCAB.write_text(new_text, encoding="utf-8")

    # 立即读回验证
    verify = VOCAB.read_text(encoding="utf-8")
    if verify == new_text:
        print(f"写入验证: 成功")
    else:
        print(f"写入验证: 失败！文件内容与预期不符")

    print(f"\n共修改 {len(changes)} 个条目：")
    for c in changes:
        flags = []
        if c["title_changed"]:
            flags.append("标题")
        if c["meaning_changed"]:
            flags.append("释义")
        print(f"  L{c['line']}: {c['old_name']} → {c['new_name']}  [{','.join(flags)}]")


if __name__ == "__main__":
    main()
