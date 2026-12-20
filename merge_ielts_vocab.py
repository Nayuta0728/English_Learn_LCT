import csv, re, os, xlrd
from collections import defaultdict
from openpyxl import Workbook
from openpyxl.styles import Font

BASE = r'd:/English_learn/notes/雅思词汇'
OUT_CSV = os.path.join(BASE, '雅思词汇合并去重.csv')
OUT_XLSX = os.path.join(BASE, '雅思词汇合并去重.xlsx')

# PDF 排版导致的词尾截断，映射为 xls 中的完整词形
FIX_WORD = {'internationalizatio': 'internationalization', 'unaccommodatin': 'unaccommodating'}


def clean(text):
    s = str(text or '').replace('\r', '').replace('\n', '')
    s = re.sub(r'[ \t]+', ' ', s).strip()
    return s


def norm(word):
    return re.sub(r'\s+', ' ', clean(word)).lower()


def read_csv(name, tag):
    with open(os.path.join(BASE, name), encoding='utf-8-sig') as f:
        rows = list(csv.reader(f))[1:]
    return [dict(word=clean(r[1]), ipa=clean(r[2]), definition=clean(r[3]), source=tag) for r in rows]


def read_xls(sheet_name, tag):
    wb = xlrd.open_workbook(os.path.join(BASE, '雅思词汇EXCEL词-乱序版.xls'))
    sh = wb.sheet_by_name(sheet_name)
    return [dict(word=clean(sh.cell_value(r, 1)), ipa=clean(sh.cell_value(r, 2)),
                 definition=clean(sh.cell_value(r, 3)), source=tag) for r in range(sh.nrows)]


records = []
records += read_csv('雅思词汇9400_extracted.csv', '9400')
records += read_csv('雅思词汇8000_乱序版_extracted.csv', '8000')
records += read_xls('常用8000', '8000')
records += read_xls('全部9400', '9400')
print('total records from 4 sources:', len(records))

groups = defaultdict(list)
for rec in records:
    w = norm(rec['word'])
    w = FIX_WORD.get(w, w)
    groups[w].append(rec)
print('unique normalized words:', len(groups))

merged = []
for w, items in sorted(groups.items()):
    words = {x['word'] for x in items}
    canonical = next((x for x in items if norm(x['word']) == w), items[0])['word']
    best_def = max(items, key=lambda x: (len(x['definition']), x['source'] == '9400'))['definition']
    ipas = [x['ipa'] for x in items if x['ipa']]
    best_ipa = max(ipas, key=len) if ipas else ''
    tags = sorted({x['source'] for x in items}, key=lambda t: (0 if t == '9400' else 1, t))
    merged.append([len(merged) + 1, canonical, best_ipa, best_def, '+'.join(tags)])

print('merged rows:', len(merged))
print('source distribution:', {t: sum(1 for r in merged if r[4] == t) for t in sorted({r[4] for r in merged})})

# 校验：每个来源的每个词（修正词形后）都必须出现在结果中
merged_words = {norm(r[1]) for r in merged}
missing = defaultdict(list)
for rec in records:
    w = norm(rec['word'])
    w = FIX_WORD.get(w, w)
    if w not in merged_words:
        missing[rec['source']].append(rec['word'])
print('missing per source:', {k: (len(v), v[:10]) for k, v in missing.items()})
assert not missing, '存在漏词'

# 抽样：验证 PDF 截断的释义已被 xls 完整版覆盖
for target in ['address', 'internationalization', 'unaccommodating', 'apartment', 'abbreviate', 'abide']:
    row = next((r for r in merged if norm(r[1]) == target), None)
    print('sample', row)

with open(OUT_CSV, 'w', encoding='utf-8-sig', newline='') as f:
    wcsv = csv.writer(f)
    wcsv.writerow(['序号', '单词', '音标', '释义', '来源'])
    wcsv.writerows(merged)

wb = Workbook()
ws = wb.active
ws.title = '雅思词汇合并'
ws.append(['序号', '单词', '音标', '释义', '来源'])
for c in ws[1]:
    c.font = Font(bold=True)
for r in merged:
    ws.append(r)
for col, width in zip('ABCDE', [8, 26, 26, 85, 12]):
    ws.column_dimensions[col].width = width
ws.freeze_panes = 'A2'
ws.auto_filter.ref = f'A1:E{ws.max_row}'
wb.save(OUT_XLSX)
print('CSV:', OUT_CSV)
print('XLSX:', OUT_XLSX)
