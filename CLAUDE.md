# CLAUDE.md

本文件为 CodeBuddy（及任何 AI 模型）在本项目工作时的指引。**启动时必读。**

---

## 项目概述

`English_learn` 是一个基于《Linux Kernel Development (3rd Edition)》（Robert Love 著）的技术英语学习项目。核心目标：通过结构化语法分析 + 词汇管理 + 艾宾浩斯复习，提升技术英语阅读能力。

**核心原则：先建立句法结构，再确定中文表达。禁止逐词翻译。**

---

## 项目结构

```
English_learn/
├── README.md                          # 项目规范（完整工作流 + 格式规范，必读）
├── .codebuddy/skills/lkd-grammar.md   # 语法分析 skill 源文件（权威定义）
├── data/
│   ├── books.json                     # 书籍注册表（多书支持，登记每本书的 PDF/页码/章节映射）
│   ├── words.json                     # 单词库（JSON 数组，含 book 字段）
│   ├── review_log.csv                 # 艾宾浩斯复习记录
│   └── pdf_index/<book_id>_index.json # 每本书独立索引（毫秒级查询）
├── notes/
│   ├── grammar.md                     # 语法分析笔记
│   └── vocabulary.md                  # 词汇笔记
└── scripts/
    ├── build_pdf_index.py             # 构建 PDF 索引（按书）
    ├── sentence_lookup.py             # 句子查重 + 书中检索（按书）
    ├── review_planner.py              # 艾宾浩斯复习计划（交互式）
    ├── review_reminder.py             # 复习提醒（当天首次提问时调用，按书）
    ├── vocab_quiz.py                  # 研究院测验
    └── word_stats.py                  # 单词统计
```

**关键：`README.md` 包含完整规范，本文件是快速指引。两者冲突时以 `README.md` 和 `.codebuddy/skills/lkd-grammar.md` 为准。**

---

## 必读文件

任何模型在本项目工作时，**必须先读 `README.md`**，它包含：
- 句子来源判定工作流（查重 + 书中检索 + 笔记分流）
- 语法分析工作流（Step 0→3→2→1→4→5→6→翻译→易错点，固定顺序）
- 技术语境词义检查表
- 翻译原则
- 笔记格式规范（`grammar.md` / `vocabulary.md` / `words.json`）
- 复习提醒工作流（当天首次提问时执行）

---

## 核心工作流

### 0. 当天首次提问时：复习提醒

```bash
python scripts/review_reminder.py --book lkd     # 指定书复习；省略 --book 用 default_book
```

- 依据艾宾浩斯遗忘曲线（1, 2, 4, 7, 15, 30 天）判定到期条目
- 生成 `notes/review_today.md` 复习清单，终端输出文件路径，用户在 VSCode 打开预览可点击跳转
- 单词只显示英文，链接到 `vocabulary.md#word`；语法句子链接到 `grammar.md#例句x`
- 输出后自动标记已复习，推进到下一个间隔
- 积压合并：每条目独立计算，不堆积多个周期

### 1. 用户输入英语句子时

**第 1 步：查重 + 书中检索**
```bash
python scripts/sentence_lookup.py "句子内容" --book --normalize
```

输出两行：
- 第 1 行（笔记查重）：`NOT_FOUND` / `FOUND_IN_GRAMMAR|Ch.X` / `FOUND_IN_VOCAB` / `FOUND_IN_WORDS|Ch.X`
- 第 2 行（书中检索）：`NOT_IN_BOOK` / `FOUND_IN_BOOK|页码|章节|原文`

**第 2 步：笔记分流**

| 检索结果 | 笔记分流 | 出处标注 |
|-|-|-|
| 本书句子 + 语法问题 | `notes/grammar.md` | `Ch.X, p.页码` |
| 本书句子 + 词汇问题 | `notes/vocabulary.md` | `Ch.X, p.页码` |
| 非本书句子 + 语法问题 | `notes/grammar.md` | `外部资料` |
| 非本书句子 + 词汇问题 | `notes/vocabulary.md` | `外部资料` |

**第 3 步：查重命中则不重复追加**，询问用户是否更新/重新分析。

### 2. 语法分析输出顺序（严格固定）

```
句子定位 → Step 0 → Step 3 → Step 2 → Step 1 → Step 4 → Step 5 → Step 6 → 翻译 → 易错点
```

- **Step 0**：扫描所有谓语动词和连接词，建立动词列表
- **Step 3**：长句切分（用表格分出主句/各从句，先展示骨架）
- **Step 2**：判断主句五大句型
- **Step 1**：识别主句谓语和主语
- **Step 4**：逐个分析从句
- **Step 5**：修饰关系判断（表格列出）
- **Step 6**：技术表达/术语说明
- **翻译**：最后给出中文
- **易错点**：本句容易误判的地方

### 3. 用户输入单词时

```bash
python scripts/sentence_lookup.py "单词" --book --word
```

返回单词首次出现的完整句子（用于情景记单词），记录到 `notes/vocabulary.md` 和 `data/words.json`。

**若用户指明章节**（如"第三章：单词：concurrency"）：必须在该章节内检索，而非全书首次出现：
```bash
python scripts/sentence_lookup.py "单词" --book --word --chapter Ch.3
```
记录时以章节内首次出现的句子为准。

---

## 脚本命令参考

### 构建 PDF 索引（首次使用时）

```bash
python scripts/build_pdf_index.py            # 构建索引（md5 变化时自动重建）
python scripts/build_pdf_index.py --force    # 强制重建
python scripts/build_pdf_index.py --info     # 查看索引信息
```

索引存于 `data/pdf_index/lkd_index.json`。PDF 路径硬编码在脚本中：
`D:\QLDownload\七年级上试卷\Linux Kernel Development (3rd Edition) (Love R.) .pdf`

页码偏移：PDF 物理页码 - 27 = 书的印刷页码。

### 句子查重 + 检索

```bash
python scripts/sentence_lookup.py "句子"                          # 仅查重笔记
python scripts/sentence_lookup.py "句子" --normalize               # 查重（归一化匹配）
python scripts/sentence_lookup.py "句子" --book                    # 仅书中检索
python scripts/sentence_lookup.py "句子" --book --normalize        # 查重 + 书中检索
python scripts/sentence_lookup.py "单词" --book --word             # 单词首次出现句子（全书）
python scripts/sentence_lookup.py "单词" --book --word --chapter Ch.3  # 限定 Ch.3 内首次出现
```

### 艾宾浩斯复习

```bash
python scripts/review_planner.py              # 查看今日复习清单
python scripts/review_planner.py --due        # 仅输出待复习单词列表
python scripts/review_planner.py --mark word  # 标记某单词已复习
```

复习间隔：1, 2, 4, 7, 15, 30 天。

### 复习提醒（当天首次提问时调用）

```bash
python scripts/review_reminder.py              # 正常模式：输出并自动标记已复习
python scripts/review_reminder.py --check      # 预览模式：仅查看不标记
python scripts/review_reminder.py --mark-only  # 仅标记不输出
```

- 覆盖单词 + 语法句子，依据艾宾浩斯曲线判定到期条目
- 生成 `notes/review_today.md` 复习清单，终端输出路径，VSCode 打开预览可点击跳转
- 单词只显示英文，链接 `vocabulary.md#word`，语法链接 `grammar.md#例句x`
- 输出即视为已复习，自动推进到下一个间隔
- 记录文件：`data/review_log.csv`

### 词汇测验

```bash
python scripts/vocab_quiz.py                          # 选择题（默认 10 题）
python scripts/vocab_quiz.py -t fill -n 5             # 填空题 5 题
python scripts/vocab_quiz.py -t spell -n 5            # 拼写题 5 题
python scripts/vocab_quiz.py -c ch.1                  # 只考 Ch.1 的单词
```

题型：`choice`（给释义选单词）、`fill`（给原句挖空）、`spell`（给释义拼写）。

### 单词统计

```bash
python scripts/word_stats.py          # 文本报告（按首字母/词性/难度/章节）
python scripts/word_stats.py --json   # JSON 格式输出
```

---

## 数据格式规范

### `data/words.json`（单词库）

```json
[
  {
    "word": "concurrency",
    "pos": "n.",
    "meaning": "并发性（技术语境）",
    "example": "原句内容",
    "chapter": "Ch.1",
    "difficulty": "medium",
    "added_date": "YYYY-MM-DD"
  }
]
```

注意：`difficulty` 在现有数据中为字符串（`easy`/`medium`/`hard`），`README.md` 中描述为 1-5 数字。**以现有数据格式（字符串）为准**。

### 笔记目录结构（按日期划分）

`notes/grammar.md` 和 `notes/vocabulary.md` 必须按日期划分：
- 文件顶部 `## 目录`，列出所有日期及条目（含锚点链接）
- 每个日期用 `## YYYY-MM-DD` 二级标题
- 新增条目：当天日期标题已存在则追加，不存在则新增并更新目录
- grammar.md 条目标题 `### 例句X`（无空格），锚点 `#例句x`
- vocabulary.md 条目标题 `### word`，锚点 `#word`

### `notes/grammar.md`（语法分析笔记）

每个分析条目格式：
```markdown
### 例句X
- **原句:** "原句内容"
- **出处:** Chapter X, p.XX

#### 句子边界扫描 (Step 0)
#### 长句切分 (Step 3)  ← 表格
#### 主句分析 (Step 2 + Step 1)
#### 从句分析 (Step 4)
#### 修饰关系 (Step 5)  ← 表格
#### 技术表达 (Step 6)
#### 翻译
#### 易错点
```

**关键：`**原句:**` 格式必须严格一致**，`sentence_lookup.py` 用正则 `\*\*原句:?\*\*\s*["']?(.+?)["']?\s*$` 提取查重。

### `notes/vocabulary.md`（词汇笔记）

```markdown
### word
- **词性.** 中文释义（技术语境）
- **原型:** rectify（本词即原形；用户原文为 rectified）   ← 新条目必填（见「原型规则」）
- **原句:** "原句内容"
- **出处:** Chapter X, p.XX
- **小标题:** Xxx
- **备注:** 相关词/派生词/技术语境特殊含义/本意与句中义区分
```

**原型规则（必执行）**：`word` 主键必须是**原型本身**，不要记录变化/派生形态。用户若给出派生形态（过去式/过去分词、加前后缀、副词 -ly 等），取其基础原型作为词条，在 `原型` 字段及备注说明词源/本义，并注明用户给出的原形态：
- 动词过去式/分词 → 记原形：`rectified`→`rectify`、`scaled`→`scale`、`monopoliz`→`monopolize`
- 加后缀派生 → 记基础词：`pathological`→`pathology`、`guaranteed`→`guarantee`、`graphical`→`graphic`、`mutually`→`mutual`
- 加 -ly 副词 → 形容词原形：`evidently`→`evident`、`involuntarily`→`involuntary`
- 短语/固定搭配 → 按短语整体记录：`in light of`、`periods of`
- 本身即原形 → 直接记，备注可补本义/词源：`iron`(铁/硬件)、`pedestrian`、`overhaul`、`par`(标准)、`rectify`、`scale`

> **适用范围**：仅对**未来新记录**的词生效。已存在的历史条目（如已按 `scaled`/`rectified` 等形态记录的）与复习记录（review_log.csv）**不回溯修改**。`words.json` 对应条目也需含 `prototype` 字段。

**记忆法规则（提倡，但不硬套）**：提倡**词根词缀拆解记忆法**——对适合拆分的派生词，在备注中做词根+词缀拆解，帮助联想：
- `rectify`：`rect-`（正确，拉丁 *rectus*）+ `-ify`（使…）→ 使正确化 = 纠正
- `pathological`：`patho-`（疾病，希腊 *pathos*）+ `-logical`（…学的）→ 病理学的
- `mutual`：`mut-`（交换，拉丁 *mutuus*）→ 互相的
- `exclusive`：`ex-`（out）+ `clud-`（关闭，拉丁 *claudere*）+ `-ive` → 排他的

**不能硬套**：若单词不是清晰派生结构、或词源不适合拆分（单纯词、本族词、拆分会误导），改用其它记忆法——本义与句中义区分（如 `iron` 铁→硬件）、联想记忆、例句+近义反义对比、短语整体记（如 `in light of`）。判定：拆解后**能增进理解且准确**才写，否则留空或换方法。

### `data/review_log.csv`（复习记录）

CSV 格式，字段：`word, added_date, review_count, last_reviewed, next_review`。

---

## 技术语境词义（不可用普通词义）

| 词 | 普通义 | 技术语境义 |
|-|-|-|
| trap | 陷阱 | 异常/硬件陷入 |
| stake | 赌注 | 风险/利害关系 |
| primitive | 原始的 | 基础机制/基本操作 |
| utility | 效用 | 工具程序 |
| chore | 杂务 | 系统维护任务 |
| policy | 政策 | 策略（如调度策略） |
| abend | — | 异常终止 |
| panic | 恐慌 | 内核崩溃 |

---

## 依赖

- Python 3
- `pdfplumber`（PDF 文本提取，仅 `build_pdf_index.py` 需要）

```bash
pip install pdfplumber
```

---

## 工作准则

1. **先读 README.md**：任何模型启动时先读 `README.md`，避免"乱来"。
2. **先结构后翻译**：语法分析必须按固定顺序（Step 0→3→2→1→4→5→6→翻译→易错点），禁止跳步直接给翻译。
3. **先查重再写入**：写入笔记前调用 `sentence_lookup.py` 查重，避免重复记录。
4. **写入前先读取**：写入笔记文件前先读取确认，写入后告知用户位置，不得假装已写入。
5. **技术语境释义**：技术术语按技术语境释义，不采用普通词义。
6. **保留技术上下文**：分析时保留 Linux Kernel Development 的技术背景。
7. **当天首次提问先复习提醒**：用户当天第一次提问时，先执行 `python scripts/review_reminder.py`，再处理新请求。
8. **笔记按日期划分**：grammar.md 和 vocabulary.md 必须按日期（`## YYYY-MM-DD`）划分，顶部有目录索引，新增条目同步更新目录。
9. **每次回答先确认当天日期**（重要）：任何回答前先核对当前日期（读取会话提供的 `current_time` 或系统日期），用于：① 写入 `added_date` / 按日期分组时填**真实当天**日期；② 判断复习周期、隔天判断；③ 不要沿用上一次对话的"今天"。日期一旦跨天（如从 14 号到 15 号）必须更新，不得用过期的"今天"。
10. **输出顺序固定**：先展示 Step 3 长句切分（骨架），再逐步深入细节。
11. **长难句详尽，简单句简要**：根据句子复杂度调整分析深度。

---

## 章节页码映射（LKD 3rd Edition）

| 章节 | 标题 | PDF 起始页 | 印刷页码 |
|-|-|-|-|
| Ch.1 | Introduction to the Linux Kernel | 21 | 1 |
| Ch.2 | Getting Started with the Kernel | 37 | 11 |
| Ch.3 | Process Management | 51 | 23 |
| Ch.4 | Process Scheduling | 71 | 44 |
| Ch.5 | System Calls | 85 | 58 |
| Ch.6 | Interrupts and Interrupt Handlers | 101 | 73 |
| Ch.7 | Bottom Halves and Deferring Work | 115 | 88 |
| Ch.8 | Kernel Synchronization Methods | 133 | 106 |
| Ch.9 | Kernel Synchronization Introduction | 151 | 124 |
| Ch.10 | Timers and Time Management | 167 | 140 |
| Ch.11 | Memory Management | 187 | 160 |
| Ch.12 | Virtual Filesystem | 205 | 178 |
| Ch.13 | The Block I/O Layer | 225 | 198 |
| Ch.14 | Process Address Space | 241 | 214 |
| Ch.15 | The Page Cache and Readahead | 261 | 234 |
| Ch.16 | Devices and Modules | 277 | 250 |
| Ch.17 | Debugging | 297 | 270 |
| Ch.18 | Portability | 313 | 286 |
| Ch.19 | Patches, Hacking, and the Community | 331 | 304 |
| Ch.20 | Appendices | 349 | 322 |

页码偏移量：PDF 物理页码 - 27 = 印刷页码。
