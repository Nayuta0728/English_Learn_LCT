---
name: lkd-grammar
description: 针对《Linux Kernel Development》及同类技术英语长难句的句法分析工作流。先建立句法结构再翻译，而非逐词翻译。适用于 Linux 内核文档、RFC、C/C++ 技术书籍、操作系统/嵌入式/体系结构英文资料、雅思阅读长难句。
trigger: 当用户提供英语长难句（尤其来自技术文档）并要求分析语法结构、拆解句型、或进行技术英语长难句解析时触发
---

# Skill: lkd-grammar

针对技术英语长难句，按照固定流程拆解，核心原则：**不要先翻译，再分析。必须先建立句法结构，再确定中文表达。**

## 用户分析偏好

用户希望：

1. 优先分析语法结构，不需要长篇背景介绍。
2. 必须指出每个成分的身份：S 主语 / V 谓语 / O 宾语 / C 补语 / 定语 / 状语。
3. 解释为什么这样划分，说明判断方法。
4. 不直接告诉答案，要说明判断方法。
5. 对 Linux Kernel Development 保留技术上下文。

---

## 句子来源判定工作流（输入句子时首先执行）

当用户输入一个英语句子或单词时，**先判定来源并查重**，再决定写入哪个笔记文件。

### 前置：确保 PDF 索引存在

首次使用时，需先构建 PDF 索引（一次性操作）：
```bash
python scripts/build_pdf_index.py
```
索引存于 `data/pdf_index/lkd_index.json`，后续查询毫秒级返回。PDF 不变则无需重建。

### 判定流程

**第 1 步：查重 + 书中检索（一条命令完成）**

```bash
python scripts/sentence_lookup.py "句子内容" --book --normalize
```

输出两行：
- 第 1 行（笔记查重）：`NOT_FOUND` / `FOUND_IN_GRAMMAR|Ch.X` / `FOUND_IN_VOCAB` / `FOUND_IN_WORDS|Ch.X`
- 第 2 行（书中检索）：`NOT_IN_BOOK` / `FOUND_IN_BOOK|页码|章节|原文`

若查询单词首次出现的句子（情景记单词）：
```bash
python scripts/sentence_lookup.py "concurrency" --book --word
```

**若用户指明章节（如"第三章：单词：concurrency"）：**
- 必须在该章节内检索单词首次出现的句子，而非全书首次出现
- 命令：先加 `--word` 检索全书首次出现，若返回章节与用户指明的不符，则用 `--chapter Ch.X` 参数限定章节内检索（该参数见下方"章节内检索"说明）
- 记录时章节和页码以用户指明的章节内的检索结果为准
- 示例：用户说"第三章：altogether"，脚本 `--word` 返回 Ch.1 p.7（全书首次），但用户要的是 Ch.3 内的出处，应改用 `--chapter Ch.3` 重新检索

**第 2 步：根据检索结果判定笔记分流**

| 检索结果 | 笔记分流 | 说明 |
|-|-|-|
| 本书句子 + 语法问题 | `notes/grammar.md` | 标注 `出处: Ch.X, p.页码` |
| 本书句子 + 纯词汇问题 | `notes/vocabulary.md` | 标注 `出处: Ch.X, p.页码`，用于情景记单词 |
| 非本书句子 + 语法问题 | `notes/grammar.md` | 标注 `出处: 外部资料`，正常分析 |
| 非本书句子 + 词汇问题 | `notes/vocabulary.md` | 标注 `出处: 外部资料`，正常记录 |
| 用户明确指定笔记目标 | 以用户指定为准 | 跳过自动分流 |

**核心规则：无论是否本书句子，都记录到对应笔记。本书句子额外标注章节和页码。**

**第 3 步：若查重命中笔记**

- `FOUND_IN_GRAMMAR`：告知用户该句已在语法笔记中，询问是否更新/重新分析。
- `FOUND_IN_VOCAB` / `FOUND_IN_WORDS`：告知用户该句已在词汇笔记中，询问是否补充语法分析。
- 命中则不重复追加，避免笔记膨胀。

**第 4 步：若书中检索命中**

- 提取页码和章节信息，写入笔记的 `出处` 字段。
- 若是单词检索（`--word`），返回首次出现的完整句子，用于情景记单词。
- **若用户指明章节，必须在该章节内检索**（见第 1 步说明），以章节内首次出现的句子为准。

### 索引维护

- **首次构建**：`python scripts/build_pdf_index.py`
- **强制重建**：`python scripts/build_pdf_index.py --force`（PDF 更换后使用）
- **查看索引信息**：`python scripts/build_pdf_index.py --info`
- 脚本会通过 md5 自动判断是否需要重建，正常情况无需手动干预。

---

## 分析工作流

### Step 0：句子边界扫描（最高优先级）

在寻找谓语之前，先扫描全句的动词和连接词，建立动词列表。

**扫描三类元素：**

1. **所有谓语动词**（有时态变化、能独立构成句子）
2. **所有连接词**：and / but / or / that / which / what / when / where / why / because / if / unless
3. **所有非谓语**：doing / done / to do

**核心原则：不要根据连接词判断结构，要根据谓语数量判断。**

例：`The kernel catches a trap and then initiates the transition.`
动词列表：catches（谓语）、initiates（谓语）
→ 至少包含两个并列谓语，and 连接的是两个谓语而非两个名词。

例：`It enforces its own rules and the stakes are certainly higher.`
动词列表：enforces（谓语）、are（谓语）
→ 两个谓语 = 两个句子，and 连接两个句子，`rules and stakes` 不是一个宾语。

### Step 1：寻找主句谓语（第一优先级）

不要先看连接词（what / that / which / when / because / if）。先找真正的谓语动词。

判断标准：
1. 是否有时态变化？
2. 是否能独立构成句子？
3. 是否承担主句动作？

例：`What the kernel has to do varies by architecture.`
先找 `varies`，再问谁 varies → `What the kernel has to do`，故 what 从句 = 主语。

### Step 2：确定五大基本句型

1. **主谓 (S+V)**：The process exits.
2. **主谓宾 (S+V+O)**：The kernel initializes devices.
3. **主系表 (S+be+C)**：The kernel is stable.
4. **主谓双宾 (S+V+IO+DO)**：The kernel gives processes resources.（第一个宾语通常是人/对象）
5. **主谓宾补 (S+V+O+C)**：Keep the door open.（补语描述宾语状态）

### Step 3：长句切分

**原则1：先删除插入成分。**
遇到 `名词, doing..., 谓语` 先去掉中间部分。
例：`The stakes, managing the entire system as the kernel does, are higher.` → `The stakes are higher.`，doing 是插入说明。

**原则2：不要看到 and 就合并。**
检查第二个名词后是否有谓语。
例：`It enforces rules and the stakes are higher.` 实际是 and 连接两个句子：`It enforces rules.` + `The stakes are higher.`

### Step 4：从句判断

#### 从句快速判断表

| 形式 | 功能 | 判断依据 |
|-|-|-|
| noun + that + 完整句 | 同位语从句/定语从句 | 看前面名词是否抽象名词；从句是否完整 |
| verb + that + 完整句 | 宾语从句 | that 整体作宾语 |
| be + that + 完整句 | 表语从句 | 解释主语 |
| noun + which/that + 缺成分 | 定语从句 | 修饰名词，从句内部缺少成分 |
| what + S + V | 名词性从句 | what = the thing that |
| prep + which + 完整句 | 介词+which定语从句 | 还原为 prep + this/it |

#### what 从句（名词性从句，不能作状语）
- 主语：`What he said is true.` = 他说的话是真的。
- 宾语：`I know what he said.` = 我知道他说的话。
- 表语：`This is what he said.` = 这就是他说的。
判断：看整个 what 从句在句子中的位置。

#### that 从句
- **宾语从句**：`I know that Linux is powerful.`（that 后整体作 know 的宾语）
- **表语从句**：`The fact is that Linux is open.`
- **同位语从句**：`The fact that Linux is open is important.`（解释抽象名词）

#### 定语从句
特点：前面必须有先行词。结构 `noun + that/which/who + clause`。
例：`the book that I bought`。判断：从句内部缺少成分。

### Step 5：介词 + which 定语从句（高频技术表达）

- **by which**：`the method by which developers gain knowledge` = 通过这种方法
- **in which**：`the way in which Linux handles memory`（还原：Linux handles memory in this way）
- **through which**：`the mechanism through which data is transferred` = 数据通过该机制传输

### Step 6：介词短语判断

#### 修饰关系判断优先级

遇到修饰结构，不直接判断定语，按以下顺序判断：

**1. 看逻辑对象（最优先）**
例：`Using floating point inside the kernel`
`inside the kernel` 修饰 `Using`（动作），不是 `floating point`（名词）。因为回答"在哪里使用"→ 修饰动作。

**2. 抽象名词 + of（通常表内容）**
- `view of Linux` = 对 Linux 的认识（不是定语从句）
- `knowledge of how TCP works` = 关于 TCP 工作方式的知识

**3. 名词 + with（通常表拥有）**
- `kernel with USB support` = 带 USB 支持的 kernel

#### 通用判断
- **名词 + 介词短语**：通常修饰名词。`kernel with support for USB` = 带 USB 支持的内核
- **动词 + 介词短语**：通常修饰动作。`run the program in kernel space` = 在内核空间运行程序
判断方法：问它回答"什么东西？"还是"在哪里/什么时候/如何发生？"

### Step 7：doing 的判断

看到 -ing 不要立即认为谓语。检查是否已有谓语。

1. **动名词（名词）**：`Using floating point requires saving registers.`（Using floating point=S, requires=V, saving registers=O）
2. **现在分词作状语**：`The table maps symbols, providing addresses.`（providing 补充说明）
3. **现在分词作定语**：`a running process`（running 修饰 process）

### Step 7.5：to do 判断

看到 `to + 动词`，不默认认为是目的状语。Linux 文档大量出现 to provide / to select / to boot / to compile。

**1. 目的状语**（表目的）
`The scheduler runs to select a process.` = 调度器运行以选择进程。

**2. 不定式作宾语**（接在 attempt/try/want/need 等动词后）
`The kernel attempts to recover.` = kernel 尝试恢复。

**3. 后置修饰**（修饰前面的名词）
`The mechanism to handle interrupts.` = 用于处理中断的机制。

**判断方法**：看 to do 与哪个词存在逻辑关系——修饰动作（目的）？作动词宾语？修饰名词（后置定语）？

### Step 8：be used 结构区分

- **be used to do**（被用于做）：`This tool is used to debug.`
- **be used to doing**（习惯于做）：`Developers are used to debugging.`
- **used to do**（过去常常）：`Linux used to support this.`

### Step 9：祈使句识别

特点：动词原形开头。`Consult the documentation.` = `(You) consult the documentation.`
不要误判为省略 that 的定语从句。判断：有没有先行词？没有则大概率祈使句。

---

## 技术语境词义检查

不要直接采用普通词义。遇到以下词须按技术语境释义：

| 词 | 普通义 | 技术语境义 |
|-|-|-|
| trap | 陷阱 | 异常/硬件陷入 |
| stake | 赌注 | 风险/利害关系 |
| primitive | 原始的 | 基础机制/基本操作 |
| utility | 效用 | 工具程序 |
| chore | 杂务 | 系统维护任务 |
| policy | 政策 | 策略（如调度策略） |
| mechanism | 机制 | 机制/实现方式 |
| abend | — | 异常终止（abnormal end） |
| panic | 恐慌 | 内核崩溃 |

---

## 技术英语固定表达

- **all too often**：整体意为"经常到令人不满"。`Makefiles all too often contain errors.`
- **set about doing**：开始着手做。`set about providing services`
- **in case**：以防。`Keep a backup in case the system fails.`
- **catch a trap**：操作系统语境 = 捕获异常/陷入，不是"抓陷阱"
- **stake**：技术语境 = 风险/利害关系，非"赌注"。`The stakes are high.` = 风险很高

---

## 技术英语翻译原则

1. **不逐词翻译**
   - 错误：`The kernel catches a trap.` → 抓住一个陷阱
   - 正确：内核捕获一次异常。

2. **保留技术抽象关系**
   - 错误：`view of how kernel works` → 内核工作的视图
   - 正确：对内核工作方式的理解

3. **英语后置修饰转换为中文前置**
   - `a mechanism through which data is transferred`
   - → 数据通过该机制传输的机制
   - → 用于传输数据的机制

---

## 最终翻译流程

禁止：看到英文 → 立即中文翻译。

1. 找谓语：真正动作是什么？
2. 找主语：谁执行动作？
3. 找宾语：动作作用于什么？
4. 处理修饰：定语 / 状语 / 插入语 / 从句
5. 最后组织中文。

---

## Linux Kernel 文档长句检查表

遇到长句按此顺序检查并输出：

- [ ] Step 0：扫描所有谓语动词和连接词，建立动词列表
- [ ] Step 3：长句切分（先展示！用表格分出主句/各从句）
- [ ] Step 2：判断主句五大句型
- [ ] Step 1：识别主句谓语和主语
- [ ] Step 4：逐个分析从句（类型、主干、功能）
- [ ] Step 5：判断所有修饰关系（表格列出）
- [ ] Step 6：技术语义词义检查
- [ ] 翻译
- [ ] 易错点

---

## 笔记记录规则

分析完成后生成笔记内容（原句、结构分析、新增语法点、易错点）。

**写入规则：**
- 若当前环境支持文件操作，则追加到对应笔记文件（`notes/grammar.md` 或 `notes/vocabulary.md`）。
- 若不支持文件操作，则输出可复制的 Markdown 供用户手动粘贴。
- 不得假装已写入文件——写入前先读取文件确认，写入后简要告知用户写入位置。

**笔记分流（无论是否本书句子都记录）：**
- 语法问题（句法分析、从句、修饰关系等）→ `notes/grammar.md`
- 词汇问题（生词、词义、用法等）→ `notes/vocabulary.md`
- 本书句子：出处标注 `Chapter X, p.页码`（从 PDF 索引获取）
- 非本书句子：出处标注 `外部资料` 或用户提供的来源

**笔记目录结构（按日期划分）：**
- `notes/grammar.md` 和 `notes/vocabulary.md` 必须按日期（天）划分章节
- 文件顶部有 `## 目录`，列出所有日期及其下的条目（含锚点链接）
- 每个日期用 `## YYYY-MM-DD` 作为二级标题
- 新增条目时：
  1. 若当天日期的二级标题已存在，追加到该日期下
  2. 若当天日期的二级标题不存在，在文件末尾新增 `## YYYY-MM-DD`，并更新顶部目录
  3. 同步更新目录中的日期链接和条目链接
- 目录格式示例：
  ```markdown
  ## 目录
  - [2026-08-09](#2026-08-09)
    - [例句 1：Robert Love's contribution...](#例句-1) （Ch.1 p.22）
  ```
- grammar.md 的条目标题用 `### 例句X`（无空格），锚点为 `#例句x`（小写）
- vocabulary.md 的条目标题用 `### word`，锚点为 `#word`

---

## 输出格式

### 语法分析输出顺序（必须按此顺序展示和记录）

分析结果按以下顺序输出，先展示整体结构（主句/从句切分），再逐步深入细节：

1. **句子定位**（多行结构，必须包含以下字段）：
   ```
   出处：Chapter X (章节英文标题)，p.XX
   小标题：小节标题（**严禁凭上下文猜测**；由 `python scripts/lookup_section.py --fix-md` 基于原句从 PDF 索引自动定位；索引无标题时填"无"）
   ```
   - 章节号和页码必须来自 `sentence_lookup.py --book` 的检索结果，不得手写或猜测
   - 页码以脚本返回的印刷页码为准；若用户指明版本不同，以用户为准并注明
2. **Step 0 句子边界扫描**（动词列表 + 谓语数量 → 判断句型复杂度）
3. **Step 3 长句切分**（先展示！用表格分出主句部分、各从句部分，让人一眼看清结构）
4. **Step 2 主句句型**（五大句型之一）
5. **Step 1 主句谓语识别**（谓语是什么、主语是谁）
6. **Step 4 从句逐个分析**（每个从句的类型、主干、功能）
7. **Step 5 修饰关系判断**（表格列出每个修饰成分修饰谁）
8. **Step 6 技术表达**（固定表达/术语说明）
9. **翻译**（最后给出中文）
10. **易错点**（本句容易误判的地方）

### 语法分析输出格式（追加到 `notes/grammar.md`）

```markdown
### 例句X
- **原句:** "原句内容"
- **出处:** Chapter X (章节英文标题)，p.XX（本书句子）或 外部资料（非本书句子）
- **小标题:** 小节标题（**严禁凭上下文猜测**；由 `python scripts/lookup_section.py --fix-md` 基于原句从 PDF 索引自动定位；索引无标题时填"无"）

#### 句子边界扫描 (Step 0)
- **动词列表:** 谓语1, 谓语2, ... (标注每个是谓语/非谓语)
- **连接词:** unless, in which case, ...
- **谓语数量:** N → 主句 + N-1 个从句，整句为复合句

#### 长句切分 (Step 3)
| 层级 | 结构 | 文本 |
|-|-|-|
| 主句 | S+V+O | the process resumes execution... |
| 从句1 (条件状语) | unless... | unless a higher-priority process... |
| 从句2 (关系从句) | in which case... | in which case the scheduler... |

#### 主句分析 (Step 2 + Step 1)
- **句型:** 主谓宾 (S+V+O)
- **谓语:** resumes
- **主语:** the process
- **宾语:** execution

#### 从句分析 (Step 4)
1. **从句1:** unless 引导条件状语从句，主干 S+V+C，...
2. **从句2:** in which case 关系从句，指代...，被动语态，...

#### 修饰关系 (Step 5)
| 修饰成分 | 修饰对象 | 类型 |
|-|-|-|
| Upon exiting the kernel | resumes | 时间状语 |
| in user-space | resumes execution | 地点状语 |
| to select... | is invoked | 目的状语 |

#### 技术表达 (Step 6)
- user-space / kernel-space: 用户空间/内核空间
- runnable: 可运行状态
- ...

#### 翻译
中文翻译

#### 易错点
1. ...容易误判为...
2. ...
```

### 词汇记录输出（追加到 `notes/vocabulary.md`）

```markdown
### word
- **词形变化:** （有就放在这里，没有则省略）
- **词性.** 中文释义（技术语境）
- **原句:** "原句内容"
- **出处:** Chapter X (章节英文标题)，p.XX（本书句子）或 外部资料（非本书句子）
- **小标题:** 小节标题（**严禁凭上下文猜测**；由 `python scripts/lookup_section.py --fix-md` 基于原句从 PDF 索引自动定位；索引无标题时填"无"）
- **备注:** 相关词/派生词/技术语境特殊含义
```

---

## 核心思想

英语技术阅读不是逐词翻译。核心能力链路：

```
单词 → 短语 → 句法角色 → 句子结构 → 技术含义
```

先建立结构，再理解意义。

不要问：这个词是什么意思？
先问：这个词在句子里干什么？

---

## 注意事项

- 必须严格遵循"先结构后翻译"流程，不得跳步直接给翻译。
- **输出顺序固定**：必须先展示 Step 3 长句切分（主句/从句表格），再逐步深入 Step 2 → Step 1 → Step 4 → Step 5 → Step 6 → 翻译。先给整体骨架，再填细节。
- 每次分析必须执行 Step 0 句子边界扫描，建立动词列表。
- 技术术语保留英文或中英对照，按技术语境释义。
- 长难句分析要详尽，简单句简要分析即可。
- 笔记写入前先查重（调用 `scripts/sentence_lookup.py`），避免重复记录。

---

## 复习提醒工作流（当天首次提问时执行）

当用户当天第一次提问时（无论是语法分析还是词汇记录），**先执行复习提醒**，再处理用户的新请求。

### 执行命令

```bash
python scripts/review_reminder.py
```

### 脚本行为

1. **提取所有条目**：从 `data/words.json` 读单词，从 `notes/grammar.md` 解析语法条目（按 `### 例句X` + 日期分组）
2. **遗忘曲线判定**：依据艾宾浩斯间隔（1, 2, 4, 7, 15, 30 天）判定哪些条目今天到期
3. **积压合并**：每个条目独立计算，不会因多天未复习而堆积多个周期。某条目应昨天复习但今天才问，只输出一次，输出后推进到下一个间隔
4. **输出格式**：
   - 单词：直接显示单词、释义、原句（过长截断）
   - 语法句子：输出 `notes/grammar.md#例句-x` 锚点链接（可点击跳转），不输出全文
5. **自动标记已复习**：输出后默认用户已复习，自动推进到下一个复习间隔，写入 `data/review_log.csv`

### 输出方式

脚本生成临时复习清单文件 `notes/review_today.md`，在终端输出文件路径。

**终端输出示例：**
```
[复习清单已生成] D:\English_learn\notes\review_today.md
  在 VSCode 中打开此文件（Ctrl+Shift+V 预览），点击链接可跳转到笔记具体位置。
  共 14 项待复习。
[已标记] 14 项已推进到下一个复习周期。
```

**`notes/review_today.md` 内容示例（VSCode Markdown 预览中可点击跳转）：**
```markdown
# 今日复习提醒（艾宾浩斯遗忘曲线）

## 单词（2 个）

1. [concurrency](vocabulary.md#concurrency)
2. [alternative](vocabulary.md#alternative)

## 语法句子（1 个）

1. [例句2](grammar.md#例句-2)

---
共 3 项待复习（单词 2 + 语法 1）。
```

**输出规则：**
- 脚本生成 `notes/review_today.md`（相对路径链接，VSCode 预览可跳转）
- 终端输出文件绝对路径，用户在 VSCode 中打开并预览
- 单词只显示英文单词本身，不输出释义/原句/中文
- 单词链接：`[word](vocabulary.md#word)`
- 语法链接：`[例句X](grammar.md#例句-x)`
- 不在聊天输出中放链接（聊天链接会用浏览器打开，无法跳转到 VSCode 编辑器）

### 命令参数

- `python scripts/review_reminder.py`：正常模式，输出并自动标记
- `python scripts/review_reminder.py --check`：预览模式，仅查看不标记
- `python scripts/review_reminder.py --mark-only`：仅标记不输出

### 复习记录文件

`data/review_log.csv`，字段：
- `item_key`：单词名 或 `grammar:例句X`
- `item_type`：word / grammar
- `added_date`：添加日期
- `review_count`：已复习次数
- `last_reviewed`：上次复习日期
- `next_review`：下次复习日期（DONE 表示已完成全部周期）
- `last_output_date`：上次输出提醒的日期

### 注意事项

- 每条目独立计算复习周期，不会因积压而堆积
- 输出即视为已复习，自动推进（不需要用户手动 --mark）
- 语法句子输出锚点链接而非全文，避免刷屏
- `review_planner.py` 仍可用于单词的交互式复习（`--mark word` 手动标记）
