import json

p = 'data/words.json'
data = json.load(open(p, encoding='utf-8'))

new = [
    {'word': 'tactics', 'pos': 'n.', 'meaning': '战术；策略（tactic 的复数）', 'example': 'A change in tactics', 'chapter': '外部资料', 'difficulty': 'medium', 'added_date': '2026-08-25', 'book': 'other', 'prototype': 'tactic'},
    {'word': 'notorious', 'pos': 'adj.', 'meaning': '臭名昭著的；声名狼藉的', 'example': 'the most notorious museum robberies', 'chapter': '外部资料', 'difficulty': 'medium', 'added_date': '2026-08-25', 'book': 'other', 'prototype': 'notorious'},
    {'word': 'boldness', 'pos': 'n.', 'meaning': '大胆；无畏；冒失', 'example': 'captured the public imagination for their ingenuity or boldness', 'chapter': '外部资料', 'difficulty': 'medium', 'added_date': '2026-08-25', 'book': 'other', 'prototype': 'bold'},
    {'word': 'ingenuity', 'pos': 'n.', 'meaning': '巧思；独创力；精巧', 'example': 'captured the public imagination for their ingenuity or boldness', 'chapter': '外部资料', 'difficulty': 'medium', 'added_date': '2026-08-25', 'book': 'other', 'prototype': 'ingenuity'},
]

data.extend(new)
json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('total:', len(data))
print('last4:', [(d['word'], d['prototype']) for d in data[-4:]])
