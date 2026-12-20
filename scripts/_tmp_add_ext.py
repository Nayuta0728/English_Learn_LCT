import json

NOTE_PATH = r'd:/English_learn/notes/其它图书笔记/vocabulary.md'
WORD_PATH = r'd:/English_learn/data/words.json'

example = ('Nearly 250 years ago, Adam Smith identified two potential constraints '
           'on economic specialization: the "extent of the market" and the inevitable risks.')

block = '''
## 2026-09-09

### 例句1
- **完整句:** "Nearly 250 years ago, Adam Smith identified two potential constraints on economic specialization: the "extent of the market" and the inevitable risks."

#### specialization
- **n.** 专业化；专门化
- **原型:** specialize（动词；用户原文为名词 specialization）
- **原句:** "constraints on economic specialization"
- **词形变化:** specialize（v. 专门从事）/ specialist（n. 专家）/ special（adj. 专门的）
- **备注:** spec-（种类/看，拉丁 specere）+ -ial + -ize + -ation → 专门化。economic specialization 经济专业化。

#### extent
- **n.** 范围；程度；限度
- **原型:** extent（本词即原形）
- **原句:** "the "extent of the market""
- **备注:** ex-（向外）+ tend-（伸展，拉丁 tendere）→ 向外伸展的范围 = 程度/范围。the extent of the market 市场范围。

#### inevitable
- **adj.** 不可避免的；必然发生的
- **原型:** inevitable（本词即原形）
- **原句:** "the inevitable risks"
- **备注:** in-（不）+ evit-（避免，拉丁 evitare）+ -able（可…的）→ 无法避免的 = 不可避免的。
'''

with open(NOTE_PATH, encoding='utf-8') as f:
    note = f.read()
if not note.endswith('\n'):
    note += '\n'
note += block
with open(NOTE_PATH, 'w', encoding='utf-8') as f:
    f.write(note)

entries = [
    {
        "word": "specialization",
        "pos": "n.",
        "meaning": "专业化；专门化",
        "example": example,
        "chapter": "外部资料",
        "book": "other",
        "prototype": "specialize（动词原型；用户原文为名词 specialization）",
        "difficulty": "medium",
        "added_date": "2026-09-09"
    },
    {
        "word": "extent",
        "pos": "n.",
        "meaning": "范围；程度；限度",
        "example": example,
        "chapter": "外部资料",
        "book": "other",
        "prototype": "extent（本词即原形）",
        "difficulty": "easy",
        "added_date": "2026-09-09"
    },
    {
        "word": "inevitable",
        "pos": "adj.",
        "meaning": "不可避免的；必然发生的",
        "example": example,
        "chapter": "外部资料",
        "book": "other",
        "prototype": "inevitable（本词即原形）",
        "difficulty": "easy",
        "added_date": "2026-09-09"
    }
]

with open(WORD_PATH, encoding='utf-8') as f:
    data = json.load(f)
data.extend(entries)
with open(WORD_PATH, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print('added', len(entries), 'words; words.json total', len(data))
