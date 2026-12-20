---
name: make-quiz
description: 根据单词库 data/words.json 生成测验题（选择题/填空题/拼写题），可对话输出或调用 scripts/vocab_quiz.py 运行交互式测验。
---

# /make-quiz — 生成单词测验

按 `.codebuddy/skills/make-quiz.md` 的规范，基于 `data/words.json` 生成复习测验。

**执行要点（务必逐条遵守）：**

1. **读取单词库**：从 `data/words.json` 加载单词。
2. **确定参数**：
   - 题型：choice（选择题）/ fill（填空题）/ spell（拼写题）/ mixed（混合），默认 mixed
   - 题数：默认 10 题（可按用户要求调整）
   - 范围：全部 / 指定章节（chapter）/ 指定难度（difficulty）
3. **生成题目**：
   - 选择题：给中文释义，从 4 个选项选正确单词（干扰项优先同领域词，增加区分度）
   - 填空题：给原句挖空目标单词，用户填入（确保例句含目标词）
   - 拼写题：给中文释义 + 首字母提示，拼完整单词
4. **输出方式**：
   - 对话模式：逐题呈现，用户作答后给出评分与错题回顾
   - 或调用 `python scripts/vocab_quiz.py` 运行交互式测验
5. 测验结束给出得分与错题回顾。

如果用户指定了题型/范围/题数，按指定生成；否则默认 10 道混合题。
