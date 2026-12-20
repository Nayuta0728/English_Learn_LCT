#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import argparse
import json
import random
import sys
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "words.json"


def load_words() -> list:
    if not DATA_FILE.exists():
        print(f"[错误] 单词库不存在: {DATA_FILE}")
        sys.exit(1)
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def gen_choice_quiz(words: list, n: int) -> list:
    """生成选择题: 给释义选单词"""
    if len(words) < 4:
        print("单词库不足 4 个，无法生成选择题。")
        return []
    n = min(n, len(words))
    selected = random.sample(words, n)
    quizzes = []
    for target in selected:
        # 从其余单词中取 3 个干扰项
        others = [w for w in words if w["word"] != target["word"]]
        distractors = random.sample(others, 3)
        options = distractors + [target]
        random.shuffle(options)
        answer_idx = options.index(target)
        quizzes.append({
            "type": "choice",
            "question": target.get("meaning", "?"),
            "options": [o["word"] for o in options],
            "answer": answer_idx,
            "word": target["word"],
        })
    return quizzes


def gen_fill_quiz(words: list, n: int) -> list:
    """生成填空题: 给原句，挖空目标单词"""
    eligible = [w for w in words if w.get("example")]
    if not eligible:
        print("没有带例句的单词，无法生成填空题。")
        return []
    n = min(n, len(eligible))
    selected = random.sample(eligible, n)
    quizzes = []
    for target in selected:
        example = target["example"]
        word = target["word"]
        # 用下划线替换原句中的目标词（不区分大小写）
        import re
        blanked = re.sub(re.escape(word), "____", example, flags=re.IGNORECASE)
        quizzes.append({
            "type": "fill",
            "question": blanked,
            "answer": word,
            "hint": target.get("meaning", ""),
        })
    return quizzes


def gen_spell_quiz(words: list, n: int) -> list:
    """生成拼写题: 给释义和首字母，拼写完整单词"""
    n = min(n, len(words))
    selected = random.sample(words, n)
    quizzes = []
    for target in selected:
        word = target["word"]
        quizzes.append({
            "type": "spell",
            "question": target.get("meaning", "?"),
            "hint": f"首字母: {word[0]}  词长: {len(word)}",
            "answer": word,
        })
    return quizzes


def run_quiz(quizzes: list):
    if not quizzes:
        return
    score = 0
    print("=" * 55)
    print("  单词小测验")
    print("=" * 55)
    for i, q in enumerate(quizzes, 1):
        print(f"\n第 {i} 题:")
        if q["type"] == "choice":
            print(f"  释义: {q['question']}")
            for j, opt in enumerate(q["options"]):
                print(f"    {chr(65+j)}. {opt}")
            ans = input("  你的答案 (A/B/C/D): ").strip().upper()
            correct = chr(65 + q["answer"])
            if ans == correct:
                print("  ✓ 正确!")
                score += 1
            else:
                print(f"  ✗ 错误。正确答案: {correct}. {q['word']}")
        elif q["type"] == "fill":
            print(f"  原句: {q['question']}")
            print(f"  提示: {q['hint']}")
            ans = input("  填入: ").strip()
            if ans.lower() == q["answer"].lower():
                print("  ✓ 正确!")
                score += 1
            else:
                print(f"  ✗ 错误。正确答案: {q['answer']}")
        elif q["type"] == "spell":
            print(f"  释义: {q['question']}")
            print(f"  提示: {q['hint']}")
            ans = input("  拼写: ").strip()
            if ans.lower() == q["answer"].lower():
                print("  ✓ 正确!")
                score += 1
            else:
                print(f"  ✗ 错误。正确答案: {q['answer']}")

    print("\n" + "=" * 55)
    print(f"  得分: {score} / {len(quizzes)}", end="")
    pct = score / len(quizzes) * 100
    if pct == 100:
        print("  完美! 🎉")
    elif pct >= 80:
        print("  不错!")
    elif pct >= 60:
        print("  继续努力!")
    else:
        print("  需要多多复习哦!")
    print("=" * 55)


def main():
    parser = argparse.ArgumentParser(description="单词小测验生成器")
    parser.add_argument("-n", "--num", type=int, default=10, help="题目数量 (默认 10)")
    parser.add_argument("-t", "--type", choices=["choice", "fill", "spell"],
                        default="choice", help="题型 (默认 choice)")
    parser.add_argument("-c", "--chapter", type=str, help="只考指定章节的单词")
    args = parser.parse_args()

    words = load_words()
    if args.chapter:
        words = [w for w in words if w.get("chapter", "").lower() == args.chapter.lower()]
    if not words:
        print("没有可用的单词。")
        return

    if args.type == "choice":
        quizzes = gen_choice_quiz(words, args.num)
    elif args.type == "fill":
        quizzes = gen_fill_quiz(words, args.num)
    else:
        quizzes = gen_spell_quiz(words, args.num)

    run_quiz(quizzes)


if __name__ == "__main__":
    main()
