# English Learn

基于《Linux Kernel Development》等技术英语资料的语言学习项目，配套脚本和笔记体系。

> **任何模型启动时请先读本文件**，确保按项目规范执行语法分析与词汇记录，避免切换模型后"乱来"。

---

## 项目结构

```
English_learn/
├── README.md                       # 项目规范（本文件）
├── .codebuddy/skills/lkd-grammar.md # 语法分析工作流 skill 源文件
├── data/
│   ├── words.json                  # 单词库（结构化字段）
│   └── pdf_index/lkd_index.json    # PDF 句子索引（毫秒级查询）
├── notes/
│   ├── grammar.md                  # 语法分析笔记
│   └── vocabulary.md               # 词汇笔记
└── scripts/
    ├── build_pdf_index.py          # 构建 PDF 索引
    ├── sentence_lookup.py          # 句子查重 + 书中检索
    ├── review_planner.py           # 艾宾浩斯复习计划
    ├── vocab_quiz.py               # 词汇测验
    └── word_stats.py               # 单词统计
```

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
- 命令：用 `--chapter Ch.X` 参数限定章节内检索
- 记录时章节和页码以用户指明的章节内的检索结果为准
- 示例：用户说"第三章：altogether"，用 `--word` 检索全书返回 Ch.1 p.7，但用户要 Ch.3 内的出处，应改用 `--chapter Ch.3` 重新检索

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

- **首次构建（默认书）**：`python scripts/build_pdf_index.py`
- **构建指定书**：`python scripts/build_pdf_index.py --book <id>`
- **强制重建**：`python scripts/build_pdf_index.py --book <id> --force`（PDF 更换后使用）
- **查看索引信息**：`python scripts/build_pdf_index.py --info`
- 脚本会通过 md5 自动判断是否需要重建，正常情况无需手动干预。

---

## 多书支持（支持其他 PDF 书籍）

本工作流不限于《Linux Kernel Development》。任何 PDF 技术书都可接入同一套"索引-查词-语法-复习"流程，每本书独立索引、互不干扰。

### 书籍注册表 `data/books.json`

所有书籍集中登记在此，结构：

```json
{
  "default_book": "lkd",
  "books": {
    "lkd": {
      "id": "lkd",
      "title": "Linux Kernel Development",
      "short_title": "LKD",
      "pdf_path": "data/pdfs/Linux.Kernel.Development.3rd.Edition.pdf",
      "page_offset": 16,
      "first_content_page": 1,
      "chapter_map": { "Ch.1": [1, 22], "Ch.3": [37, 53] }
    },
    "csapp": {
      "id": "csapp",
      "title": "Computer Systems: A Programmer's Perspective",
      "short_title": "CSAPP",
      "pdf_path": "data/pdfs/CSAPP.pdf",
      "page_offset": 0,
      "first_content_page": 1,
      "chapter_map": { "Ch.1": [1, 60], "Ch.2": [61, 120] }
    }
  }
}
```

字段说明：
- `default_book`：省略 `--book` 时使用的书（当前 `lkd`）。
- `pdf_path`：相对项目根的 PDF 路径（放 `data/pdfs/` 下统一管理）。
- `page_offset`：印刷页码 = PDF 物理页码 - `page_offset`（封面/目录占用导致偏移时填，无偏移填 `0`）。
- `chapter_map`：章节号 → 印刷页码区间 `[start, end]`，用于自动判定句子所属章节；没有可不填（章节标记为 `unknown`，定位仍可用）。

### 接入一本新书（4 步）

1. **放 PDF**：把书放到 `data/pdfs/`，如 `data/pdfs/CSAPP.pdf`。
2. **登记**：在 `data/books.json` 的 `books` 下新增该书条目（`id` 用简短英文，如 `csapp`）。
3. **建索引**：`python scripts/build_pdf_index.py --book csapp`（首次构建索引，几千句约几秒~几十秒）。
4. **正常使用**：后续所有查词/定位/复习命令加 `--book csapp` 即可复用同一工作流。

### 各命令的 `--book` 用法

```bash
# 查重 + 书中检索（指定书）
python scripts/sentence_lookup.py "句子" --book csapp --normalize
python scripts/sentence_lookup.py "单词" --book csapp --word --chapter Ch.2

# 定位小标题（指定书）
python scripts/lookup_section.py --book csapp --word malloc --chapter Ch.9
python scripts/lookup_section.py --book csapp --fix-md   # 回填该书笔记小标题

# 复习（指定书，按书独立推进遗忘曲线）
python scripts/review_reminder.py --book csapp
```

省略 `--book` 时，所有脚本自动使用 `default_book`（当前 `lkd`），与改造前行为一致。

### 笔记与单词库的多书维度

- `data/words.json` 每条单词新增 `book` 字段（如 `"book": "lkd"`），复习时按书过滤。
- `notes/vocabulary.md` / `notes/grammar.md` 的条目通过 `出处` 行的 `Chapter X, p.XX` 体现来源书与章节；多书时建议出处也注明书名简称（如 `Chapter 3 (CSAPP), p.120`），便于区分。
- 每本书独立索引文件：`data/pdf_index/<book_id>_index.json`，互不干扰。

### 兼容性

- 旧版单书索引（`lkd_index.json`，无 `headings`/`book_id` 字段）仍可正常查询，脚本已做向后兼容，无需强制重建。
- 新书索引为完整新格式（含 `headings` 小节标题列表），`--fix-md` 回填更精确。

---

## 语法分析工作流

> **核心原则：不要先翻译，再分析。必须先建立句法结构，再确定中文表达。**

### 输出顺序（必须严格按此顺序）

```
句子定位
  ↓
Step 0  句子边界扫描（动词列表 + 谓语数量）
  ↓
Step 3  长句切分（先展示！用表格分出主句/各从句）
  ↓
Step 2  主句句型（五大句型之一）
  ↓
Step 1  主句谓语识别（谓语是什么、主语是谁）
  ↓
Step 4  从句逐个分析（类型、主干、功能）
  ↓
Step 5  修饰关系判断（表格列出）
  ↓
Step 6  技术表达（固定表达/术语说明）
  ↓
翻译
  ↓
易错点
```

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

## 笔记格式规范

### 笔记目录结构（按日期划分）

`notes/grammar.md` 和 `notes/vocabulary.md` 必须按日期（天）划分章节：

- 文件顶部有 `## 目录`，列出所有日期及其下的条目（含锚点链接）
- 每个日期用 `## YYYY-MM-DD` 作为二级标题
- 新增条目时：若当天日期标题已存在则追加，不存在则新增 `## YYYY-MM-DD` 并更新目录
- 目录格式示例：
  ```markdown
  ## 目录
  - [2026-08-09](#2026-08-09)
    - [例句1：Robert Love's contribution...](#例句1) （Ch.1 p.22）
  ```
- grammar.md 条目标题用 `### 例句X`（无空格），锚点为 `#例句x`（小写）
- vocabulary.md 条目标题用 `### word`，锚点为 `#word`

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

**单句单词**（一个句子只出 1 个词汇）：

```markdown
### word
- **词形变化:** 常见同族词形（有就放在这里，没有则省略该行）
- **词性.** 中文释义（技术语境）
- **原句:** "原句内容"
- **出处:** Chapter X (章节英文标题)，p.XX（本书句子）或 外部资料（非本书句子）
- **小标题:** 小节标题（**严禁凭上下文猜测**；由 `python scripts/lookup_section.py --fix-md` 基于原句从 PDF 索引自动定位；索引无标题时填"无"）
- **备注:** 相关词/派生词/技术语境特殊含义
```

**多词同句**（同一个句子里出现多个要记录的词汇——这是高频场景，必须按此格式）：

- 在当天日期块内，用一个 `### 例句N`（N 为数字，无空格、不带字母后缀）作分组标题。
- 分组下**第一行给完整原句**（字段名 `**完整句:**`），只写一次，绝不重复。
- 其下每个词汇各用 `### word` 子标题，**原句只摘取该词所在的片段**，不重复整句。
- 每条仍带 `原型` / `备注` 等原有字段。

```markdown
### 例句N
- **完整句:** "Brazil had urged countries to back a final deal even if it fell short of their expectations, arguing it was vital to signal continued commitment to tackling climate change at a time when multilateral diplomacy is fraying."

#### vital
- **词形变化:** 副词 vitally；名词 vitality（生命力/活力）
- **adj.** 至关重要的；必不可少的
- **原型:** vital
- **原句:** "it was vital to signal continued commitment"
- **备注:** vit（生命，vita=life）+ -al → 至关重要的。常见：vital to/for sth、it is vital to do。近义：crucial、essential。

#### tackle
- **v.** 应对；处理；解决（问题 / 挑战）
- **原型:** tackle（tackling 是现在分词）
- **原句:** "commitment to tackling climate change"
- **备注:** 本义"（橄榄球）擒抱"，引申"着手处理/对付"。to tackling 中 tackling 是动名词，作介词 to 的宾语。
```

### 词形变化字段（按需记录）

记录词汇时，若该词有常见的同族词形（其他词性 / 名词 / 副词 / 动词等），用 `**词形变化:**` 字段集中列出：

若记录该字段，必须放在词条标题后的第一行，位于词性、音标和原句之前；没有可记录的词形变化时省略该行。

- 形容词 → 副词、名词
- 动词 → 名词（动名词 / 抽象名词）、形容词
- 名词 → 动词、形容词

```markdown
- **词形变化:** reciprocally（副词）/ reciprocate（动词）/ reciprocation（名词）/ reciprocity（名词，互惠）
```

**记录原则**：

- **有就记，没有不写**：不存在该词形的，不要凑、不要写"无"、不要解释原因。
- **不写废话**：不要出现"xxx 没有副词形式所以不记录"这类说明。
- 笔记是给学习者看的，写出有用信息即可。

> 非本书句子（外部资料）同样适用上述"多词同句"格式，出处标 `外部资料`，章节字段省略。外部图书笔记统一放在 `notes/其它图书笔记/` 下，与 lkd 笔记物理隔离。

### 原型规则（必填）

记录单词时，**`word` 主键必须是原型本身，不要记录变化/派生形态**。用户若给出派生形态（过去式/过去分词、加前后缀、副词 -ly 等），取其基础原型作为词条，在 `prototype` 字段及备注中说明词源/本义，并注明用户给出的原形态。

- 动词形态（过去式/过去分词/第三人称单数）→ 记原形（如用户给 `rectified` → 记 `rectify`，`scaled` → `scale`）
- 形容词/副词加后缀（-ly, -ous, -al, -ive ...）→ 记基础词（如 `graphical` → `graphic`，`mutually` → `mutual`）
- 短语（如 `in light of`、`periods of`）→ 按短语整体记录
- 名词复数 / 比较级等 → 记基础形式

> **适用范围**：仅对**未来新记录**的词生效。已存在的历史条目与复习记录（review_log.csv）不回溯修改。

`prototype` 字段在 `words.json` 和 `vocabulary.md` 的「原型」行都需出现。

### 记忆法规则（提倡，但不硬套）

**提倡词根词缀拆解记忆法**：对适合拆分的派生词，在备注中做词根+词缀拆解。示例：

- `rectify`：`rect-`（正确，拉丁 *rectus*）+ `-ify`（使…）→ 使正确化 = 纠正
- `pathological`：`patho-`（疾病，希腊 *pathos*）+ `-logical`（…学的）→ 病理学的
- `mutual`：`mut-`（交换，拉丁 *mutuus*）→ 互相的
- `exclusive`：`ex-`（out）+ `clud-`（关闭，拉丁 *claudere*）+ `-ive` → 排他的

**但不能硬套**：若单词不是清晰的派生结构、或词源不适合拆分（单纯词、本族词、拆分会误导），改用其它记忆法——本义与句中义区分、联想记忆、例句 + 近义反义对比、短语整体记。判定原则：拆解后**能增进理解且准确**才写，否则留空或换方法。

### 单词入库 JSON 结构（`data/words.json`）

```json
{
  "word": "concurrency",
  "pos": "n.",
  "meaning": "并发（技术语境）",
  "example": "原句内容",
  "chapter": "Ch.3",
  "difficulty": 3,
  "added_date": "2026-08-09"
}
```

字段说明：
- `word`：单词
- `pos`：词性（n. / v. / adj. / adv. 等）
- `meaning`：中文释义（技术语境优先）
- `example`：原句内容
- `chapter`：章节（如 `Ch.3`），非本书句子填 `外部资料`
- `difficulty`：难度等级 1-5
- `added_date`：添加日期（YYYY-MM-DD）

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
- 笔记写入前先读取文件确认，写入后简要告知用户写入位置，不得假装已写入。
- **每次回答先确认当天日期**：任何回答前先核对当前日期（会话 `current_time` 或系统日期），用于填写 `added_date`、按日期分组、判断复习/隔天周期；不得沿用上一次对话的"今天"，跨天必须更新。
- **笔记严禁废话**：笔记是给学习者本人看的，不是给 AI 看的。不得写解释性、道歉性、自我说明类的话（如"xxx 没有副词形式所以不记录""已为您记录""上文提到过"等）。有用信息就写，没有就不写，不凑、不注释、不多此一举。
- **⚠️ 词汇条目禁止中文冗余元标注（形态/同根提示）**：记录单词时只写**英文原型**本身，不得附加中文说明性后缀，尤其禁止这类写法——`outraged（原型 outrage）`、`push through（短语）`、`含"决定"相关变形`、`及其名词`、`同时记录其名词和缺席的英文`、`和他的常用意思区分` 等"解释我在怎么记/还记了什么"的中文元标注一律不写。正确做法：①直接用原型做词条标题（如 `#### outrage`、`#### push through`），不需要在标题里写"（原型…）"；②额外的同根词/派生词（decision、disaster、absence 等）作为**独立的普通词条**正常记录即可，不要写成"含XX变形""及其名词"这种括号式备注；③若用户要求"区分常用意思"，直接用英文释义的不同义项分列，不要写"和他的常用意思区分"这种中文指令式句子。简言之：词条里只有词、英文释义、原型、例句、必要英文备注，绝不出现"我在记什么/怎么记"的中文旁白。
- **⚠️ 用户给例句 = 外部资料，必须记到 `notes/其它图书笔记/`**：当用户直接丢来一段例句（含词汇）并要求"记录词汇"时，这属于**外部资料**（非 LKD 本书句子），无论是否已做过句子来源判定，都必须写入 `notes/其它图书笔记/vocabulary.md`（或该目录下的外部笔记），**绝对禁止**写入 `notes/vocabulary.md`（那是 LKD 书专用词汇本）。判定逻辑修正为：①用户显式给例句/新闻/外部段落 → 直接归外部资料、写 `notes/其它图书笔记/`；②只有用户明确说"来自 LKD 第 X 章/本书原句 + 章节页码"时才写 `notes/vocabulary.md`。若分不清，先问用户"这是 LKD 书里的还是外部资料"，不要默认写主笔记。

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
   - 脚本生成 `notes/review_today.md` 复习清单文件，终端输出文件路径
   - 用户在 VSCode 中打开该文件（Ctrl+Shift+V 预览），点击链接跳转到笔记具体位置
   - 单词：只显示英文单词，链接到 `vocabulary.md#word`（不输出释义/原句/中文）
   - 语法句子：链接到 `grammar.md#例句x`（只显示标题）
5. **自动标记已复习**：输出后默认用户已复习，自动推进到下一个复习间隔，写入 `data/review_log.csv`

### 命令参数

```bash
python scripts/review_reminder.py              # 正常模式：输出并自动标记
python scripts/review_reminder.py --check      # 预览模式：仅查看不标记
python scripts/review_reminder.py --mark-only  # 仅标记不输出
```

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

---

## 示例（参考格式）

> 以下为完整分析的格式示例，实际分析时按工作流执行查重和检索。

### 例句：Robert Love's contribution...

**句子定位**
- 出处：Chapter 1 (Introduction to the Linux Kernel)，p.22（本书句子）
- 小标题：Preface（前言部分）

**Step 0 句子边界扫描**
- **动词列表：** provides（谓语）、can gain（谓语）、are supposed to provide（谓语）、set about providing（非谓语 doing）
- **连接词：** by which、what、and、how
- **谓语数量：** 3 个谓语 → 主句 + 2 个从句，整句为复合句

**Step 3 长句切分**
| 层级 | 结构 | 文本 |
|-|-|-|
| 主句 | S+V+O | Robert Love's contribution provides a means... |
| 从句1 (定语) | by which... | by which experienced developers can gain that essential view... |
| 从句2 (宾语) | what services... | what services the kernel subsystems are supposed to provide |
| 从句3 (宾语) | how they set about... | how they set about providing them |

**Step 2 主句句型**
- 主谓宾 (S+V+O)：S=Robert Love's contribution, V=provides, O=a means

**Step 1 主句谓语识别**
- 谓语：provides
- 主语：Robert Love's contribution

**Step 4 从句逐个分析**
1. **by which 从句**：介词+which 定语从句，修饰先行词 a means。主干：developers can gain view。by which = by this means。
2. **what services 从句**：名词性从句，作 of 的宾语。what services = the services that。
3. **how 从句**：名词性从句，作第二个 of 的宾语。set about providing = 着手提供。

**Step 5 修饰关系**
| 修饰成分 | 修饰对象 | 类型 |
|-|-|-|
| by which... | a means | 定语从句 |
| of what services... | view | 介词短语作定语 |
| of how they... | view（并列） | 介词短语作定语 |
| essential | view | 形容词定语 |

**Step 6 技术表达**
- set about doing：开始着手做（固定表达）
- are supposed to provide：应当提供
- kernel subsystems：内核子系统

**翻译**
Robert Love 的贡献提供了一种途径，通过它有经验的开发者可以建立起这样一种核心认识：内核子系统应当提供哪些服务，以及它们如何着手提供这些服务。

**易错点**
1. `by which` 容易误判为状语从句，实际是修饰 a means 的定语从句。
2. `what services` 容易误判为疑问句，实际是名词性从句作 of 的宾语。
3. 两个 `of` 容易漏掉其中一个，导致 view 的修饰范围理解不全（两个 of 并列修饰 view）。
