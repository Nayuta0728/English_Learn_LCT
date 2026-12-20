import re, json

# 清理 原型/meaning 字段里的废话：
#   - "本词即原形"
#   - "用户原文为..."（中文旁白式元标注）
# 保留：词根词缀拆解、本义、近义反义、必要的英文备注。

def clean_proto(s):
    if not s:
        return s
    s = re.sub(r'本词即原形[，；、]?', '', s)
    s = re.sub(r'用户原文为[^），；)]*', '', s)
    s = s.replace('（）', '')
    s = re.sub(r'（[，；、]+）', '', s)
    s = re.sub(r'[，；、]+）', '）', s)
    s = re.sub(r'（[，；、]+', '（', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s

def clean_meaning(s):
    if not s:
        return s
    s = re.sub(r'（用户原文为[^）]*）', '', s)
    s = re.sub(r'本词即原形[，；、]?', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s

# ---- vocabulary.md ----
md = r'd:\English_learn\notes\其它图书笔记\vocabulary.md'
lines = open(md, encoding='utf-8').read().split('\n')
out = []
n_md = 0
for ln in lines:
    m = re.match(r'^(.*?\*\*原型:\*\*\s*)(.*)$', ln)
    if m:
        new = clean_proto(m.group(2))
        if new != m.group(2):
            n_md += 1
        ln = m.group(1) + new
    out.append(ln)
open(md, 'w', encoding='utf-8').write('\n'.join(out))

# ---- words.json ----
jp = r'd:\English_learn\data\words.json'
data = json.load(open(jp, encoding='utf-8'))
n_j = 0
for e in data:
    if 'prototype' in e:
        nv = clean_proto(e['prototype'])
        if nv != e['prototype']:
            n_j += 1
        e['prototype'] = nv
    if 'meaning' in e and ('用户原文为' in e['meaning'] or '本词即原形' in e['meaning']):
        nm = clean_meaning(e['meaning'])
        if nm != e['meaning']:
            n_j += 1
        e['meaning'] = nm
json.dump(data, open(jp, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(jp, 'a', encoding='utf-8').write('\n')

print('vocabulary.md 原型行已清理:', n_md)
print('words.json 字段已清理:', n_j)
