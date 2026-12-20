---
name: analyze-sentence
description: 分析英语句子语法结构，生成语法笔记追加到 notes/grammar.md。适用于精读《Linux Kernel Development》时学习长难句。
trigger: 当用户提供一个英语句子并要求分析其语法结构时触发
---

# Skill: analyze-sentence

对用户提供的英语句子（任意技术书籍/资料）进行语法分析，生成结构化笔记。

> **多书支持**：句子来源书通过 `data/books.json` 登记、用 `--book <id>` 区分（详见 README「多书支持」）。笔记 `出处` 行建议注明书名简称（如 `Chapter 3 (CSAPP), p.120`），多书时便于区分。

## 工作流程

1. **识别句子类型**：简单句 / 并列句 / 复合句 / 并列复合句
2. **划分句子成分**：
   - 主语 (Subject)
   - 谓语 (Predicate)
   - 宾语 (Object)
   - 表语 (Predicative)
   - 定语 (Attributive)
   - 状语 (Adverbial)
   - 补语 (Complement)
3. **识别从句**：
   - 主语从句、宾语从句、表语从句、同位语从句
   - 定语从句（限制性/非限制性）
   - 状语从句（时间/原因/条件/让步/目的/结果等）
4. **标注特殊语法现象**：
   - 被动语态、虚拟语气、倒装、省略、强调结构
   - 非谓语动词（不定式/动名词/分词）
   - it 作形式主语/宾语
5. **生成翻译**：提供准确的中文翻译
6. **追加笔记**到 `notes/grammar.md`

## 输出格式

追加到 `notes/grammar.md`：

```markdown
### 例句 X
- **原句:** "原句内容"
- **出处:** Chapter X, p.XX (若用户提供)
- **语法点:** 主要语法点名称
- **分析:**
  1. 成分划分说明
  2. 从句识别说明
  3. 特殊语法现象说明
- **翻译:** 中文翻译
```

## 使用示例

用户输入：
> 分析这句话: When a process invokes a system call, the kernel executes on behalf of the process, but in kernel mode, where it has access to all kernel memory.

应输出完整的语法分析，包含时间状语从句、并列句、非限制性定语从句的识别。

## 注意事项

- 分析要详尽但不啰嗦，重点突出。
- 翻译要符合中文表达习惯，技术术语保留英文。
- 如果句子简单，简要分析即可。
