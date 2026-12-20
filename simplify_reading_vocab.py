import csv, os
from openpyxl import Workbook
from openpyxl.styles import Font

BASE = r'd:/English_learn/notes/雅思词汇'
SRC = os.path.join(BASE, '雅思阅读分类词汇_extracted.csv')
OUT_CSV = os.path.join(BASE, '雅思阅读分类词汇_精简.csv')
OUT_XLSX = os.path.join(BASE, '雅思阅读分类词汇_精简.xlsx')

with open(SRC, encoding='utf-8-sig') as f:
    rows = list(csv.reader(f))[1:]

out = []
prev_title = None
for r in rows:
    title = (r[1] + ' ' + r[2]).strip()
    display_title = '' if title == prev_title else title
    prev_title = title
    out.append([display_title, r[3], r[6], r[5]])

print('source rows', len(rows), '-> output', len(out))
print('non-empty titles', sum(1 for x in out if x[0]))
print('sample:')
for x in out[:20]:
    print(' ', x)

with open(OUT_CSV, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['标题', '单词', '索引', '中文释义'])
    w.writerows(out)

wb = Workbook()
ws = wb.active
ws.title = '阅读词汇精简'
ws.append(['标题', '单词', '索引', '中文释义'])
for c in ws[1]:
    c.font = Font(bold=True)
for x in out:
    ws.append(x)
for col, width in zip('ABCD', [55, 32, 10, 65]):
    ws.column_dimensions[col].width = width
ws.freeze_panes = 'A2'
ws.auto_filter.ref = f'A1:D{ws.max_row}'
wb.save(OUT_XLSX)
print('CSV:', OUT_CSV)
print('XLSX:', OUT_XLSX)
