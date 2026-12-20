---
name: extract-vocab
description: 从一段英文文本中提取生词并生成词汇笔记，自动追加到 notes/vocabulary.md 和 data/words.json。适用于阅读英文技术书籍或外部资料时积累词汇。新增单词必须检索 notes/雅思词汇 下的 csv 词表：音标优先用 csv 的，非雅思词在备注下一行标注。涉及生词提取、记录、雅思词汇判断、音标标注时使用。
trigger: 当用户提供一段英文文本并要求提取/记录生词时触发
---

# Skill: extract-vocab

从用户提供的英文文本（任意技术书籍/资料段落）中提取值得学习的生词，生成结构化笔记。

> **多书支持**：本工作流不限定某本书。用户提供的句子来源书通过 `data/books.json` 登记、用 `--book <id>` 参数区分（详见 README「多书支持」）。记录单词时需带 `book` 字段标明来源书（默认 `lkd`）。

## 工作流程

0. **确认当天日期**（前置动作）：每次执行前先核对当前真实日期（会话 `current_time` 或系统日期），用于 `added_date`、按日期分组、复习/隔天判断。不得沿用上一次对话的"今天"。
0.5. **检索雅思词表**（前置动作，必执行）：对每个待记录单词检索 `notes/雅思词汇/雅思词汇合并去重.csv`，确定音标来源与是否雅思词（详见下方「雅思词表检索与标注规则」）。此步骤在写笔记前完成，不得跳过。
1. **分析输入文本**：识别其中的专业词汇、生僻词、多义词。
2. **确定生词**：筛选出值得记录的单词，标准包括：
   - 计算机/内核领域专业术语（如: preempt, syscall, spinlock）
   - CET-4/6 范围外的单词
   - 在当前语境下有特殊含义的常见词
3. **为每个生词生成笔记**，包含以下字段：
  - `word`: 单词主键 **必须是原型本身**（见下方「原型规则」：用户给 derived 形态如 rectified，则记 rectify，不记变化形态）
  - `pos`: 词性（如 n. / v. / adj. / adv. / phrase）
  - `meaning`: 中文释义（结合语境）
  - `example`: 原文中的句子（尽量完整）
  - `chapter`: 章节（若用户提供）
  - `book`: 来源书 id（对应 `data/books.json`，如 `lkd`）
  - `prototype`: **原型**（见下方「原型规则」；`words.json` 必填，但 vocabulary.md 中若标题本身即原型，不写冗余的「原型」行）
  - `phonetic`: **音标**（见下方「雅思词表检索与标注规则」：命中词表优先用 csv 音标，否则自行标注标准美式 IPA；短语不写）
  - `is_ielts`: 是否雅思词（决定是否在备注下一行标注 `- **非雅思词汇**`）
  - `difficulty`: 难度（easy / medium / hard）
  - `added_date`: 当天日期 (YYYY-MM-DD)（**每次填写前先确认当前真实日期**，不得沿用上次对话的"今天"，跨天必须更新）
4. **追加到两个文件**：
  - `notes/vocabulary.md`：按字母分节追加人类可读的笔记
  - `data/words.json`：追加结构化 JSON 条目

## 分卷写入规则（重要，必执行）

外部图书笔记已按文章边界拆分为四份分卷：`notes/其它图书笔记/vocabulary/vocabulary_1.md` ~ `vocabulary_4.md`，总文件为 `notes/其它图书笔记/vocabulary.md`（= 四份分卷按序拼接）。

**新增文章/新增词条时的写入顺序**：

1. **先写入最新分卷**：默认追加到编号最大的那份（当前为 `vocabulary_4.md`），在文件末尾追加，保持既有顺序不变。
2. **再同步复制进总文件**：把同一段内容原样追加到 `notes/其它图书笔记/vocabulary.md` 末尾，使总文件与分卷保持一致。
3. 两处内容必须逐字相同；`data/words.json` 照常同步。

**禁止**：
- 不得改动分卷划分方式、不得移动或重排已有内容、不得切断任何文章；
- 不得只写总文件而漏写分卷，也不得只写分卷而漏写总文件；
- 不得用 `next()` 之类全局定位第一个同名标题来定位写入位置（同名词条可能有多条，全局定位会误删其后内容）——追加一律用文件末尾追加，改写已有条目一律用唯一片段精确替换。

**写入后必须校验**：
- 分卷与总文件行数/字节数的变化是否符合预期；
- 目标文章章节是否完整存在于两处；
- 拼接关系是否仍成立（四份分卷按序拼接 == 总文件内容区）。

## 原型规则（重要，必执行）

记录单词时，**`word` 主键必须是原型本身，不要记录变化/派生形态**。用户若给出派生形态（过去式/过去分词、加前后缀、副词 -ly 等），取其基础原型作为词条，并在备注里注明用户给出的原形态（如"用户原文为 rectified"），`prototype` 字段保留（多数情况即 `word` 本身，备注说明词源/本义）。

- **动词过去式/过去分词** → 记原形：用户给 `rectified` → 记 `rectify`；用户给 `scaled` → 记 `scale`；`monopoliz` → `monopolize`
- **加后缀的派生词** → 记基础词：用户给 `graphical` → 记 `graphic`；`mutually` → `mutual`；`pathological` → `pathology`；`guaranteed` → `guarantee`；`involuntarily` → `involuntary`
- **名词/形容词化作副词**（加 -ly）→ 记形容词原形：`evidently` → `evident`；`respectively` → `respective`
- **短语/固定搭配** → 按短语整体记录，注明构成：in light of、periods of
- **本身即原形** → 直接记，可在备注补本义/词源：pedestrian、overhaul、iron、par、evident、pathological

> **适用范围**：本规则仅对**未来新记录**的词生效。已存在的历史条目（如已按 scaled / rectified 等形态记录的）**不回溯修改**，复习记录（review_log.csv）也不动。

`prototype` 字段在 `words.json` 和 vocabulary.md 的「原型」行都需出现（历史条目保持原样，新条目按本规则）。**例外：标题本身即原型时，vocabulary.md 不写「原型」行（纯属重复）。**

## 雅思词表检索与标注规则（重要，每次新增单词必执行）

每次新增单词前，**必须先检索**雅思词表：`notes/雅思词汇/雅思词汇合并去重.csv`（UTF-8，列为 `序号,单词,音标,释义,来源`；同名 `.xlsx` 仅作备用）。这是硬性前置动作，不得跳过、不得凭印象判断。

**1. 检索与判定（用 `word` 主键匹配 csv「单词」列，大小写不敏感）**
- 命中规则：精确匹配；或规则屈折还原后匹配（复数 -s/-es、过去式 -ed、现在分词 -ing）；或英美拼写归一后匹配（organise↔organize、dialogue↔dialog、sceptical↔skeptical、-our↔-or 等）。
- 派生词不算命中：csv 有 `priority` 但无 `prioritize`，则 `prioritize` 判为非雅思。前缀/后缀派生的词，除非 csv 明确收录该词形，否则按非雅思处理。
- 短语条目不检索、不标注（含空格或"词族"字样的条目跳过）。

**2. 音标（`- **音标:**`，优先用 csv）**
- 命中 csv：**音标优先使用 csv 的「音标」列值**（用 `/…/` 包裹写入，如 csv 为 `əˈbændən` → 写 `- **音标:** /əˈbændən/`），不要另用自己拟的音标覆盖。
- 未命中 csv：自行标注标准美式 IPA（`/…/` 包裹）。
- 短语条目不写音标。
- 如果csv中没有音标，则自行标注标准美式 IPA（`/…/` 包裹）。

**3. 非雅思词标注（固定文字与位置）**
- 未命中 csv 的词，在其条目内**备注行之后紧跟一行**：
  ```markdown
  - **非雅思词汇**
  ```
- **标注位置铁律**：必须紧接在 `- **备注:**` 行的下一行，位于该词条内部、下一个 `####`/`###`/`##` 标题之前。若词条无备注行，须先补一行备注，再把标注放在备注下一行；绝不与音标/原句并列、绝不放到词条之外。
- 命中 csv 的雅思词**不加**此标注。

示例（非雅思词，对照 `lambast` 不在 csv）：
```markdown
#### lambast
- **v.** 抨击，斥责
- **音标:** /ˈlæmbæst/          ← 未命中 csv，自行标美式 IPA
- **原句:** "lambasts European leaders"
- **备注:** lam（猛烈）+ bast（猛击）→ 猛烈抨击。文中 lambasts = 猛烈抨击。
- **非雅思词汇**                 ← 备注的下一行；命中 csv 则不写此行
```

## 记忆法规则（词根词缀拆解，推荐）

**合格的词根记忆法**：在**英文词形层面**拆解为词根/词缀，每个成分给中文义，再推导出词义（语义链条）。**不写"源自拉丁/希腊"等原语言词源溯源**——用户明确不在乎词源出处，只在乎英文成分怎么拼出词义。

合格示例（用户标准）：
- `prestigious` = prestig（幻术，魔力）+ ious（形容词后缀）= 有魔力般吸引力的 → 有声望的
- `district` = di（=dis，分开）+ strict（拉紧，划出）= 划出来的区域 → 地区，行政区
- `disguise` = dis（改变/相反）+ guise（外表，方式）= 改变外表 → 伪装，掩饰
- （词族联想）`strict`：strict（拉紧/划出界限）→ strict（严格的）、restrict（re- 再 + strict = 限制）、constrict（con- 一起 + strict = 收缩）

**禁止写（废话）**：
- 原语言词源溯源：如"希腊 krinein""拉丁 pavire""拉丁 fascinare"等——用户明确不需要，不要写。
- 无语义推导的纯词源搬运：如"法语 provenance（provenir），拉丁 provenire"——只说来自不解释。
- 自我说明类："注：xx 已记于例句 N"。
- 生硬拆解单纯词/古英语本族词（无法清晰拆解时，改用其它记忆法）。

**替代记忆法**（当无法清晰拆解时）：本义与句中义区分、近反义对比、联想/形象记忆、短语整体记。

**判定原则**：拆解后**能增进理解且准确**才写；否则留空或换方法。

## 输出格式

### vocabulary.md 追加格式

**唯一格式（所有句子一律按此写，不分单句/多句、不分本书/外部）**：

- 每个句子用一个 `### 例句N`（N 为数字，无空格、不带字母后缀）作分组标题，同一章节内连续编号；
- 分组下**第一行给完整原句**（字段 `**完整句:**`），只写一次，绝不重复；
- 第二行给 `**中文翻译:**`；
- 其下每个词各用 `#### word` 子标题，**原句只摘取该词所在片段**，不重复整句；`原句` 用普通引号，**不加粗不斜体**；
- 每条仍带 `音标` / `备注` 等字段；非雅思词在备注下一行加 `- **非雅思词汇**`；
- 标题本身即原型时不写「原型」行。

```markdown
### 例句N
- **完整句:** "Brazil had urged countries to back a final deal even if it fell short of their expectations, arguing it was vital to signal continued commitment to tackling climate change at a time when multilateral diplomacy is fraying."
- **中文翻译:** 巴西曾敦促各国支持一项最终协议，即便该协议未达它们的期望；它认为在多边外交日趋瓦解之际，表明继续致力于应对气候变化至关重要。

#### vital
- **词形变化:** 副词 vitally；名词 vitality（生命力/活力）
- **adj.** 至关重要的；必不可少的
- **音标:** /ˈvaɪtl/
- **原句:** "it was vital to signal continued commitment"
- **备注:** vit（生命，vita=life）+ -al → 至关重要的。常见：vital to/for sth、it is vital to do。近义：crucial、essential。

#### tackle
- **v.** 应对；处理；解决（问题 / 挑战）
- **音标:** /ˈtækl/
- **原句:** "commitment to tackling climate change"
- **备注:** 本义"（橄榄球）擒抱"，引申"着手处理/对付"。to tackling 中 tackling 是动名词，作介词 to 的宾语。
```

### 词形变化字段（按需记录）

`**词形变化:**` 字段只列**有价值、非显而易见**的词形；同一词的规律屈折一律不写。

如果记录词形变化，该字段必须放在词条标题后的第一行，位于词性、音标和原句之前；没有可记录的词形变化时省略该行。

**❌ 不记（无意义且啰嗦）**：同一词的规则形态变化，能从原型机械推出——三单 -s、现在分词 -ing、过去式/分词 -ed、规则复数 -s 等。
- 例：`straddle` 不要写 "straddles / straddling / straddled"；`delight` 不要写 "delighted / delighting"（规则屈折）。

**✅ 可记（精简、只列常用）**：
- 真正改变词性/意义的派生同族（名词↔形容词↔动词，如 `geology → geological / geologist`；`vital → vitally / vitality`）；
- 不规则变化（good→better、go→went、child→children）；
- 易混拼写变体（catalogue/catalog、defence/defense）；
- 文中实际出现、值得点明的特殊形态，在「备注」里顺带一句即可，不必单列整行。

**记录原则**：

- **有就记，没有不写**：不存在该词形的，不要凑、不要写"无"、不要解释原因。
- **不写废话**：不出现"xxx 没有副词形式所以不记录"这类说明。
- 笔记是给学习者看的，写出有用信息即可。

### 全局铁律：笔记严禁废话

笔记是给学习者本人看的，不是给 AI 看的。任何记录都不得包含：

- 解释性 / 道歉性 / 自我说明类的话（如"已为您记录""上文提到过""xxx 没有副词形式所以不记录"）
- 提到"用户要求""按你要求""本篇再记一次""便于集中复习""见例句X/例X"等笔记内部操作或交叉引用（用户明确禁止，一律不写）
- 凑字数、多此一举的备注

有用信息就写，没有就不写，不注释、不凑、不啰嗦。

> 外部图书笔记统一放 `notes/其它图书笔记/`，与 lkd 笔记物理隔离；`words.json` 中 `book` 字段填对应来源 id。

### words.json 条目格式

```json
{
  "word": "rectify",
  "pos": "v.",
  "meaning": "修正，纠正（用户原文为 rectified 过去式）",
  "phonetic": "/ˈrektɪfaɪ/",
  "is_ielts": false,
  "example": "原句内容",
  "chapter": "Ch.X",
  "book": "lkd",
  "prototype": "rectify（本词即原形；用户原文为 rectified）",
  "difficulty": "medium",
  "added_date": "2026-08-14"
}
```

## 使用示例

用户输入：
> 帮我从这段话里提取生词：The scheduler preempted the current task to maintain fairness across runnable processes.

应提取：preempt, runnable, fairness 等，生成笔记并追加到文件。

## 注意事项

- 如果单词已存在于 `data/words.json` 中，跳过或更新而非重复添加。
- 释义应结合内核语境，而非通用词典释义。
- 每次提取后告知用户新增了多少个单词。
