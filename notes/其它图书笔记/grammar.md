# 其它图书笔记

本目录用于记录**非《Linux Kernel Development》（lkd）**图书的例句与词汇/语法笔记。

## 说明

- 来源图书不固定，由用户逐条提供例句，**不检索 lkd 书本库**，按现有格式直接记录。
- 词汇记录格式参照 `../vocabulary.md`：词性、文中义、原型词根拆解、原句、出处（标注所来源图书名与章节/页码，若无则标注"外部资料"）、备注。
- 语法记录格式参照 `../grammar.md`：严格按 Step 0 → Step 3 → Step 2 → Step 1 → Step 4 → Step 5 → Step 6 → 翻译 → 易错点的顺序；原句须 `***"..."***`（加粗+斜体）。
- 非本书句子，章节信息省略（无 Chapter / p.XX 字段），出处统一标"外部资料"。
- 每条按记录日期分组，便于日后复习。

---

## 2026-08-20

### 例句1
- **原句:** ***"A joint declaration at the COP30 summit in Brazil — reached without United States participation after Washington again pulled out of the Paris climate pact — has kept fragile climate cooperation alive for the Global South, even as the talks fell short of a fossil fuel phase-out."***
- **出处:** 外部资料（COP30 气候峰会时事新闻报道，具体刊名未指明）
- **小标题:** 无（非本书，无小标题索引）

#### 句子边界扫描 (Step 0)
- **动词列表:** has kept（谓语）、reached（非谓语 done，过去分词作插入语）、pulled out（谓语，插入语内）、fell short（谓语，让步从句内）
- **连接词:** after、even as
- **谓语数量:** 3 个谓语（has kept、pulled out、fell short）→ 主句 + 2 个从句，整句为复合句

#### 长句切分 (Step 3)
| 层级 | 结构 | 文本 |
|-|-|-|
| 主句 | S+V+O+C | A joint declaration ... has kept fragile climate cooperation alive for the Global South |
| 插入语 (过去分词短语) | reached + 介词短语 | reached without United States participation after Washington again pulled out of the Paris climate pact |
| 从句 (让步状语) | even as + S+V | even as the talks fell short of a fossil fuel phase-out |

#### 主句分析 (Step 2 + Step 1)
- **句型:** 主谓宾宾补 (S+V+O+C)
- **谓语:** has kept（现在完成时）
- **主语:** A joint declaration at the COP30 summit in Brazil
- **宾语:** fragile climate cooperation for the Global South
- **宾语补足语:** alive（keep O C 结构，alive 为形容词作宾补，说明宾语状态）

#### 从句分析 (Step 4)
1. **让步状语从句 (even as):** 修饰主句谓语 has kept。主干 S+V：the talks fell short of a fossil fuel phase-out。even as = "尽管/即使"，表让步对比反差（"虽然维持了合作，但谈判仍未达成淘汰目标"）。fell short of = 未达到。
2. **时间状语 (after):** 嵌在插入语内，修饰 pulled out。主干 S+V：Washington again pulled out of the Paris climate pact。after 引导时间状语，说明 pulled out 发生在 reached 之前。

#### 修饰关系 (Step 5)
| 修饰成分 | 修饰对象 | 类型 |
|-|-|-|
| at the COP30 summit in Brazil | declaration | 介词短语作定语 |
| reached ... Paris climate pact | declaration | 过去分词短语作定语（同位说明） |
| without United States participation | reached | 介词短语作状语 |
| after Washington again pulled out of the Paris climate pact | reached | 时间状语 |
| again | pulled out | 频度状语 |
| the Paris climate | pact | 形容词定语 |
| fragile | climate cooperation | 形容词定语 |
| alive | has kept | 宾语补足语（keep O C） |
| for the Global South | climate cooperation | 介词短语作定语 |
| a fossil fuel phase-out | fell short of | 介词短语作宾语 |

#### 技术表达 (Step 6)
- **COP30**：第 30 届联合国气候变化大会（Conference of the Parties）
- **Paris climate pact / Paris Agreement**：《巴黎气候协定》
- **pull out of** = withdraw from（脱离/退出协议）
- **phase-out**：逐步淘汰（政策语境高频词）
- **fall short of** = fail to meet（未达到标准/目标）
- **fragile cooperation**：脆弱的合作（形容词修饰抽象名词）
- **even as**：尽管/即使（引导让步状语从句，表对比反差）
- **keep O C 结构**：keep ... alive（使…保持…状态）

#### 翻译
在巴西召开的 COP30 峰会上发表的一项联合声明——在美国缺席、华盛顿再次退出《巴黎气候协定》之后达成的——为全球南方维系了脆弱的气候合作，尽管此次谈判仍未达成化石燃料的逐步淘汰。

#### 易错点
1. **破折号间是过去分词短语，非完整从句**：`reached without ... pact` 是过去分词作后置定语（修饰 declaration），不是定语从句，因此整个插入语不带主谓结构。
2. **even as 不是时间连词**：容易误判为"正当…时"，实际是让步/对比含义（"尽管…"），强调主句与从句之间的反差。
3. **keep O C 结构**：alive 是宾语补足语，不是方式状语。结构是 `has kept [fragile climate cooperation] [alive]`，alive 描述宾语的状态。
4. **has kept 不可拆为 has + kept 谓宾**：has kept 是现在完成时态的复合谓语，整体作谓语，alive 才是宾补。
5. **the Global South** 是固定表达，指"全球南方"（发展中国家阵营），不是"南方的全球"。

### 例句2
- **原句:** ***"The COP30 summit, which was due to end on Friday, overran into Saturday as world leaders sought to reach an agreement at the first international climate conference held since the Trump administration abandoned cooperation on global warming for a second time."***
- **出处:** 外部资料（COP30 气候峰会时事新闻报道，具体刊名未指明）
- **小标题:** 无（非本书，无小标题索引）

#### 句子边界扫描 (Step 0)
- **动词列表:** overran（谓语）、was due（谓语，定语从句内）、sought（谓语，as 从句内）、abandoned（谓语，since 从句内）、held（非谓语 done，过去分词作后置定语）、to reach（非谓语 to do，sought 的宾语）
- **连接词:** which、as、since
- **谓语数量:** 4 个谓语（overran、was due、sought、abandoned）→ 主句 + 3 个从句，整句为复合句

#### 长句切分 (Step 3)
| 层级 | 结构 | 文本 |
|-|-|-|
| 主句 | S+V | The COP30 summit overran into Saturday |
| 从句1 (非限定性定语) | which + S+V+C | which was due to end on Friday |
| 从句2 (时间/原因状语) | as + S+V+O | as world leaders sought to reach an agreement |
| 从句3 (时间状语) | since + S+V+O | since the Trump administration abandoned cooperation on global warming for a second time |
| 修饰语 (过去分词短语) | held... | held at the first international climate conference |

#### 主句分析 (Step 2 + Step 1)
- **句型:** 主谓 (S+V)
- **谓语:** overran（overrun 的过去式，意为"超时/拖延/超过原定时限"）
- **主语:** The COP30 summit
- **状语:** into Saturday（介词短语作方向/时间状语，说明拖延到的日期）

#### 从句分析 (Step 4)
1. **从句1 (which 非限定性定语从句):** 修饰主语 The COP30 summit，补充说明峰会原定的结束时间。主干 S+V+C：The COP30 summit was due to end on Friday。be due to do = 预定做某事。which 指代 The COP30 summit。非限定性定语从句与主句间有逗号，作插入性补充说明，去掉后主句仍完整。
2. **从句2 (as 时间/原因状语从句):** 修饰主句谓语 overran，说明拖延发生时的背景。主干 S+V+O：world leaders sought to reach an agreement。as 引导时间/原因状语（"当…时/由于…"）。sought to do = 试图/谋求做某事。to reach an agreement 为不定式作宾语。
3. **从句3 (since 时间状语从句):** 修饰 held 之前的内容，说明"自…以来"召开的第一次。主干 S+V+O：the Trump administration abandoned cooperation on global warming。for a second time 为介词短语作状语，说明这是第二次放弃合作。since 引导时间状语从句（"自从…"）。

#### 修饰关系 (Step 5)
| 修饰成分 | 修饰对象 | 类型 |
|-|-|-|
| which was due to end on Friday | The COP30 summit | 非限定性定语从句 |
| on Friday | end | 时间状语 |
| as world leaders sought to reach an agreement | overran | 时间/原因状语从句 |
| an agreement | sought to reach | 不定式宾语 |
| at the first international climate conference | held | 介词短语作状语 |
| the first international climate conference held since... | conference | 过去分词短语作后置定语 |
| since the Trump administration abandoned... | held | 时间状语从句（修饰 held） |
| on global warming | abandoned cooperation | 介词短语作宾补 |
| for a second time | abandoned | 次数状语 |

#### 技术表达 (Step 6)
- **be due to do**：预定/预期做某事（= be scheduled to do）
- **overrun**：超时/超过原定结束时间（会议/项目/预算等场景高频词）
- **seek to do** = attempt to do（试图/谋求做某事）
- **abandon cooperation on sth**：放弃在某领域的合作（abandon + 抽象名词）
- **for a second time** = for the second time（第二次，强调"再次"）
- **非限定性定语从句**（non-restrictive relative clause）：由 which 引导，修饰整个主句或主句的一部分，与主句间有逗号隔开，去掉不影响主句完整。
- **过去分词作后置定语**：`held since ...` 中 held = which was held，过去分词短语修饰 conference。
- **COP30 / international climate conference**：联合国气候变化大会 / 国际气候会议

#### 翻译
COP30 峰会原定于周五结束，但在各国领导人试图达成协议的背景下，会议被拖延至周六——这是自特朗普政府第二次放弃全球变暖合作以来召开的首届国际气候会议。

#### 易错点
1. **overran 不是"覆盖"**：容易被 over- 前缀误导。overrun 在会议/时间语境中意为"超时/拖延"（超过原定时限仍未结束）。
2. **非限定性定语从句不可用 that 引导**：which 引导的非限定性定语从句（如本句 which was due to end on Friday）不能用 that 替代，这是定语从句的硬规则。
3. **as 在本句不是"如同"**：本句 as 引导的是时间/原因状语从句（"当…时/由于…"），不是方式状语或比较状语。判断：as 从句有完整的主谓宾结构，且回答"什么时候/为什么 overrun"。
4. **since 从句修饰的是 held，不是主句**：since 引导的时间状语从句修饰 held（过去分词），构成 `the first ... conference held since ...` 结构（自…以来的第一次），而不是修饰主句谓语 overran。判断：还原为 `conference that has been held since ...`。
5. **abandoned cooperation on global warming 中 on 表示"在…领域"**：on global warming = 在全球变暖问题上，cooperation on sth 是固定搭配（与…的合作/在…方面的合作），不是方式状语。

### 例句3
- **原句:** ***"We opened this COP noting the absence of the United States administration. But no one country, present or absent, could dampen the mutirao spirit," she said, referring to the Brazilian concept of collective effort for which the final, overarching political agreement at COP30 was named.***
- **出处:** 外部资料（COP30 气候峰会时事新闻报道，具体刊名未指明）
- **小标题:** 无（非本书，无小标题索引）

#### 句子边界扫描 (Step 0)
- **动词列表:** opened（谓语）、noting（非谓语 doing，伴随状语）、could dampen（谓语）、said（谓语）、referring（非谓语 doing，伴随状语）、was named（谓语，定语从句内）
- **连接词:** for which（= for which，引导定语从句，which 作介词 for 的宾语）
- **谓语数量:** 3 个主句谓语（opened、could dampen、said）+ 1 个从句谓语（was named）→ 复合句

#### 长句切分 (Step 3)
| 层级 | 结构 | 文本 |
|-|-|-|
| 主句1 | S+V+O | We opened this COP [noting ... administration] |
| 主句2 (并列，but) | S+V+O | no one country ... could dampen the mutirao spirit |
| 主句3 (间接引语引导) | S+V | she said |
| 修饰语 (现在分词) | noting ... | noting the absence of the United States administration |
| 修饰语 (现在分词) | referring to ... | referring to the Brazilian concept of collective effort |
| 从句 (定语从句) | for which + S+V+C | for which the final, overarching political agreement at COP30 was named |

#### 主句分析 (Step 2 + Step 1)
- **句型:** 主句1 主谓宾 (S+V+O)；主句2 主谓宾 (S+V+O)；主句3 主谓 (S+V，间接引语 said 后接引号内容)
- **谓语1:** opened（open 过去式，此处引申"开启/开幕"）
- **主语1:** We
- **宾语1:** this COP
- **谓语2:** could dampen（情态 + 动词， dampen = 削弱/打击）
- **主语2:** no one country, present or absent（present or absent 为形容词作后置定语，修饰 country）
- **宾语2:** the mutirao spirit
- **谓语3:** said（say 过去式，引出直接引语）

#### 从句分析 (Step 4)
1. **定语从句 (for which ... was named):** 修饰先行词 the Brazilian concept of collective effort。结构：`the final, overarching political agreement at COP30 was named for the Brazilian concept of collective effort`。关系代词 which 作**介词 for 的宾语**（for which = for the concept），还原为 `the agreement was named for the concept`（该协议以这一概念命名）。which 指代 the Brazilian concept of collective effort。本从句是非限定性定语从句（前有逗号），补充说明 concept。
   - 注意：was named 是被动语态（name A after/for B = 以 B 命名 A）。
   - the final, overarching political agreement at COP30 是主语（final 与 overarching 并列形容词修饰 agreement；at COP30 介词短语作定语）。

#### 修饰关系 (Step 5)
| 修饰成分 | 修饰对象 | 类型 |
|-|-|-|
| noting the absence of the United States administration | We opened this COP | 现在分词短语作伴随状语 |
| present or absent | no one country | 形容词作后置定语 |
| the mutirao spirit | dampen | 宾语 |
| she said | 整段引号 | 引语动词（主谓，引出直接引语） |
| referring to the Brazilian concept of collective effort | she said | 现在分词短语作伴随状语 |
| of collective effort | the Brazilian concept | 介词短语作定语 |
| for which ... was named | the Brazilian concept of collective effort | 非限定性定语从句（which 作 for 的宾语） |
| the final, overarching political | agreement | 并列形容词作定语 |
| at COP30 | agreement | 介词短语作定语 |

#### 技术表达 (Step 6)
- **open a COP / conference**：开启/召开（一届大会）—— open 此处及物，意为"开幕/启动"
- **note**：注意到；提及（此处 noting ... 为现在分词伴随状语，"注意到…的缺席"）
- **dampen (the spirit)**：削弱/打击（士气/精神）；dampen = 使沮丧/抑制
- **mutirao**：葡萄牙语，指"集体协作/集体努力"（巴西本土概念，本句专有名词保留）
- **referring to**：指的是；提及（现在分词伴随状语）
- **for which ... was named**：以…命名（name A for B）；which 作介词 for 的宾语是本题核心
- **overarching**：首要的；总体性的；包罗万象的（over- + arch 拱顶 → 覆盖全局的）
- **present or absent**：在场或不在场（形容词后置，强调"无论出席与否"）

#### 翻译
"我们开启本届 COP 时，注意到美国政府的缺席。但无论是到场还是未到场，没有任何一个国家能消减这股 mutirao（集体协作）精神，"她说，并提及这一巴西的"集体努力"概念——COP30 最终那份总体性的政治协议正是以它命名的。

#### 易错点
1. **which 在此作介词 for 的宾语，不是主语**：`for which ... was named` 中 which 是介词 for 的宾语（还原：`the agreement was named for the concept`），不是从句主语。判断：从句谓语 was named 是被动，主语是 the agreement，which 不在主语位置。
2. **for which 不能拆成 which ... for 随意换位**：介词 which 从句中，介词必须前置（for which），不能写成 `which ... was named for`（正式书面语中不规范，尤其非限定性定语从句）。
3. **named 是被动，不是主动**：was named for = "被以…命名"，不是"命名了…"。主动形式应为 `they named the agreement for the concept`。
4. **present or absent 是形容词后置定语，不是谓语**：修饰 no one country，不是独立分句，前面 no comma 构成 "country, present or absent" 的同位/修饰结构。
5. **opened 不是"打开门"**：本句 open 及物，意为"开启/召开（一届会议）"，We opened this COP = 我们召开了这届 COP。
6. **noting / referring 是现在分词伴随状语，不是谓语**：整句谓语是 opened / could dampen / said，noting 与 referring 是非谓语，分别说明 opened 与 said 的伴随状态。

---

## 2026-08-29

### 例句1
- **原句:** ***"The US also put pressure on the plans this week by asking for another step in adopting the charge if countries voted in favor of it — proposing nations explicitly opt in after the vote in a shift from a 'tacit' acceptance process."***
- **出处:** 外部资料（时事新闻，具体刊名未指明）
- **小标题:** 无（非本书，无小标题索引）

#### 句子边界扫描 (Step 0)
- **动词列表:** put（谓语）、asking（非谓语 doing，by 的宾语）、voted（谓语，if 条件从句内）、proposing（非谓语 doing，破折号后分词短语）、opt（谓语，proposing 宾语内的 that 省略从句）
- **连接词:** if、from（介词，非连接词）、in（介词）
- **谓语数量:** 2 个谓语（put、voted）+ proposing 引导的分词结构中内含 1 个谓语（opt）→ 主句 + 1 个条件从句，整句为复合句；proposing 短语为附加说明成分

#### 长句切分 (Step 3)
| 层级 | 结构 | 文本 |
|-|-|-|
| 主句 | S+V+O+状语 | The US also put pressure on the plans this week by asking for another step in adopting the charge |
| 从句 (条件状语) | if + S+V+O | if countries voted in favor of it |
| 附加说明 (现在分词短语) | proposing + 宾语(内含省略that从句) | proposing nations [that] explicitly opt in after the vote in a shift from a 'tacit' acceptance process |

#### 主句分析 (Step 2 + Step 1)
- **句型:** 主谓宾 (S+V+O)，put pressure on sth = 对…施加压力
- **谓语:** put（过去式，此处 put-put-put 不变形；put pressure on = 施压）
- **主语:** The US
- **宾语:** pressure（on the plans 介词短语作状语，说明施压对象）
- **方式状语:** by asking for another step in adopting the charge（by + doing 短语，说明"如何施压"）

#### 从句分析 (Step 4)
1. **条件状语从句 (if countries voted in favor of it):** 修饰主句谓语 put pressure（或修饰 asking for 所述行为成立的前提）。主干 S+V+O：countries voted in favor of it。if = "如果"，表条件。voted in favor of = 投票支持。
2. **proposing 分词结构:** 非谓语，不是从句。proposing 是现在分词，其逻辑宾语是 nations [that] explicitly opt in after the vote...（省略 that 的宾语从句，nations 是 opt in 的主语）。整个 `proposing nations ... opt in` 是"提出（主张）：各国在投票后明确选择加入"。

#### 修饰关系 (Step 5)
| 修饰成分 | 修饰对象 | 类型 |
|-|-|-|
| this week | put pressure | 时间状语 |
| on the plans | pressure | 介词短语作定语（施压对象） |
| by asking for another step... | put pressure | 方式状语（by doing） |
| for another step | asking | 介词短语作状语 |
| in adopting the charge | step | 介词短语作定语（step 的内容） |
| if countries voted in favor of it | put pressure / asking | 条件状语从句 |
| in favor of it | voted | 介词短语作状语 |
| — proposing nations ... opt in | the plans / 整句所述行为（美国提出的方案） | 现在分词短语作同位/补充说明（解释 another step 的具体内容） |
| after the vote | opt in | 时间状语 |
| in a shift from a 'tacit' acceptance process | after the vote / opt in | 介词短语作状语（说明变化背景） |
| from a 'tacit' acceptance process | shift | 介词短语作定语 |
| 'tacit' | acceptance process | 形容词定语 |

#### 技术表达 (Step 6)
- **put pressure on sth**：对…施加压力（固定搭配）
- **in favor of**：支持；赞成（vote in favor of = 投票支持）
- **opt in**：选择加入 / 主动 opt-in（与 opt out 相对；此处指"明确表态加入"而非默认被算作同意）
- **tacit acceptance**：默示接受 / 默认接受（tacit = 心照不宣的、未明说的）
- **in a shift from ...**：从…转变为…（shift = 转变/改变）
- **proposing 分词短语**：破折号后由现在分词 proposing 引导，逻辑主语承前为 The US（美国"提出"），补充说明主句 another step 的具体内容——即"提议各国在投票后明确选择加入"，这是对前述"additional step in adopting the charge"的阐释。

#### 翻译
美国本周还通过要求各国在投票支持该收费方案时增加一步——即提议各国在投票后明确选择加入，从而改变了原先"默示接受"的程序——来对各项计划施加压力。

#### 易错点
1. **proposing 是现在分词短语，不是定语从句，也不是主句谓语**：破折号后的 `proposing nations ... opt in` 是现在分词结构作**同位/补充说明**，修饰并解释主句里 `another step in adopting the charge` 的具体内容（"那一步"= 提议各国明确 opt in）。其逻辑主语是主句主语 The US（美国提出该主张），不是修饰某个名词的定语。
2. **proposing 的宾语是 nations opt in（省略 that 的宾语从句）**：nations 是 opt in 的主语，不是 proposing 的直接单一名词宾语；还原为 `proposing (that) nations explicitly opt in`。
3. **in a shift from a 'tacit' acceptance process 修饰的是整件事的背景**：说明这一"提议"代表程序从"默示接受"向"明确 opt-in"的转变，不是修饰 vote 的普通定语。
4. **put 是过去式原形不变**：put-put-put，此处不是现在时；put pressure on = 施压，是固定搭配而非字面"放置"。
5. **by asking ... 是方式状语，不是目的**：by + doing 表"通过…方式"，说明美国"如何"施加压力；若要表目的会用 to do。

### 例句2
- **原句:** ***"Still, the vote for a one-year delay doesn't necessarily reflect how a ballot on adopting the charge may have gone, because more countries were allowed to have their say on the delay than would have been on the actual tax."***
- **出处:** 外部资料（时事新闻，与例句1同主题）
- **小标题:** 无（非本书）

#### 句子边界扫描 (Step 0)
- **动词列表:** doesn't reflect（谓语，主句）、may have gone（谓语，how 宾语从句内，情态+完成）、were allowed（谓语，because 从句，过去被动）、would have been（谓语，than 后省略从句，虚拟/条件完成）、have（非谓语，have their say 在 to 不定式中）
- **连接词:** how（宾语从句引导词）、because（原因状语从句）、than（比较状语从句引导词）、on（介词，非连接词）
- **谓语数量:** 主句1（doesn't reflect）+ how 从句1（may have gone）+ because 从句1（were allowed）+ than 比较从句1（would have been）→ 多重复合句

#### 长句切分 (Step 3)
| 层级 | 结构 | 文本 |
|-|-|-|
| 主句 | S+V+O | Still, the vote for a one-year delay doesn't necessarily reflect [how...] |
| 宾语 (how 宾语从句) | how + S+V | how a ballot on adopting the charge may have gone |
| 原因状语从句 (because) | because + 比较句 | because more countries were allowed to have their say on the delay than [would have been on the actual tax] |
| 比较省略从句 (than) | than + S+V（省略） | than (countries) would have been (allowed to have their say) on the actual tax |

#### 主句分析 (Step 2 + Step 1)
- **句型:** 主谓宾（reflect 及物，宾语是 how 从句）
- **谓语:** doesn't reflect（否定，一般现在时，第三人称单）
- **主语:** the vote for a one-year delay（for a one-year delay 介词短语作定语，修饰 vote）
- **宾语:** how a ballot on adopting the charge may have gone（how 引导的名词性从句，"表决可能如何进行"）
- **Still** = 副词，"尽管如此/仍然"，表转折衔接。

#### 从句分析 (Step 4)
1. **how 宾语从句:** how a ballot ... may have gone。may have gone = 情态动词 + 现在完成时，表"对过去可能发生情况的推测"（那次表决结果本可能如何）。go = 进行/结果。
2. **because 原因状语从句（含 than 比较）:** more countries were allowed to have their say on the delay than would have been on the actual tax。
   - 主干：more countries were allowed to have their say on the delay（更多国家被允许就延期表态）。
   - than would have been on the actual tax 是**比较状语从句的省略形式**，比较对象为"被允许表态的国家数量"。

#### 修饰关系 (Step 5)
| 修饰成分 | 修饰对象 | 类型 |
|-|-|-|
| for a one-year delay | the vote | 介词短语作定语 |
| on adopting the charge | a ballot | 介词短语作定语 |
| Still | 整句 | 副词状语（转折衔接） |
| because more countries ... | doesn't reflect / 整句 | 原因状语从句 |
| to have their say | were allowed（主语补足结构 be allowed to do） | 不定式作主语补语 |
| on the delay | have their say | 介词短语作状语 |
| than would have been ... | more countries（比较级 more 的第二个比较项） | 比较状语从句（省略） |
| on the actual tax | (allowed to have their say) | 介词短语作状语（省略结构内承前） |

#### 技术表达 (Step 6)
- **reflect：** 反映 / 体现（此处 = "如实体现"）
- **a ballot on sth：** 关于某事的表决（on = 关于）
- **may have gone：** 可能已进行/结果如何（情态+完成，推测过去）
- **be allowed to do：** 被允许做…
- **have one's say (on sth)：** 就…表达意见 / 有发言权
- **than 比较省略：** than (countries) would have been (allowed to have their say) on the actual tax —— 省略了与主语相同的 countries 和重复的 be allowed to have their say，仅保留 would have been + 状语，避免赘复。
- **would have been：** 此处是**与过去事实相反的虚拟/含蓄条件**——暗含"如果那是就实际征税进行表决（而非延期），则(被允许表态的国家数)本会 fewer/不同"。与 because 主句 were allowed（陈述过去事实的被动）形成"事实 vs 假设"对照。

#### 翻译
尽管如此，对延期一年的表决并不一定反映出关于采纳该收费的表决本可能如何进行，因为在延期问题上被允许表态的国家，比若就实际征税进行表决时（本会被允许表态的）国家更多。

#### 易错点
1. **比较级 than 后的省略用法**：`more countries were allowed to have their say on the delay than would have been on the actual tax` 中，than 引导比较状语从句，但**主语 countries 与谓语 be allowed to have their say 被整体省略**（因与前文完全重复），仅保留 `would have been + 状语 on the actual tax`。完整还原：than (countries) would have been (allowed to have their say) on the actual tax。这是英语比较句的常规省略——对比项只在"差异处"保留，相同部分删去。
2. **were allowed（事实）vs would have been（假设）的区别**：
   - `were allowed`：一般过去时被动，**陈述已发生的事实**——在延期议题上，更多国家"确实被允许"表态了。
   - `would have been`：would + 现在完成时被动，**虚拟语气**，表示"与过去事实相反的假设/含蓄条件"——若议题换成实际征税（actual tax），则(被允许表态的国家数)本会不同（通常更少）。前者是 reality，后者是 counterfactual，二者对照凸显"议题不同→参与国数量不同"。
3. **doesn't necessarily reflect 不是否定从句**：否定词 doesn't 修饰主句 reflect，作用于"表决≠反映真实结果"；how 从句本身未被否定。
4. **may have gone 表推测过去**：may have + 过去分词 = 对过去可能性的推测（"本可能如何进行"），不是单纯的过去时。

## 2026-10-09

### 语法点：Neither + 助动词/be + 主语（倒装，承接上文否定）
- **原句:** ***"Comparing what's happening now with what life looked like half a century ago — an era that wasn't so great for everyone — isn't helping anyone. Neither is diagnosing generations and blaming their phones."***
- **出处:** 外部资料（Dubai Chocolate 文，与 vocabulary.md 2026-10-09 分节同源）
- **小标题:** 无（非本书，无小标题索引）

#### 结构
- **Neither / Nor + 助动词/be动词/情态动词 + 主语**（倒装语序：谓语提前到主语之前）。

#### 用法
- 当上句表达一个**否定含义**（或本身就是否定句），想补一句"……也不 / 同样没（帮）"时，用 **Neither/Nor + 助动词 + 主语** 的倒装结构承接。
- 本句上句核心谓语是 **isn't helping**（否定：无助于任何人），下句用 **Neither is diagnosing...** 承接，表示"诊断世代、责怪手机**也同样无助于**任何人"。
- 倒装句的动词形态须与上句**保持一致**：上句用 be 动词 is（isn't），下句倒装即 Neither **is** + 主语（diagnosing...）。

#### 同类例句
- I don't like coffee. → Neither do I.（我也不喜欢。）
- She can't swim. → Neither can her brother.（她弟弟也不会。）
- He isn't tired. → Neither am I.（我也不累。）

#### 注意（易错点）
1. 本句 Neither is 后的主语是**整个动名词短语** diagnosing generations and blaming their phones（diagnosing/blaming 为动名词，整体表单数概念），故用单数 **is**。
2. 若上句是**肯定**句，承接改用 **So + 倒装**（So is... / So do...）；只有上句为否定时才用 Neither/Nor + 倒装。
3. 区分：Neither is X（X 也不…）是**倒装承接**；而 "Neither of them is..." 中 neither 作主语（两者都不），语序正常，不是此处的倒装用法。
5. **Still 是衔接副词，不是形容词**：= "尽管如此/仍然"，起转折连接作用，不等于 still（静止的）。
