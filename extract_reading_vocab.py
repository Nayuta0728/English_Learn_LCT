import fitz, re, csv, os
from openpyxl import Workbook
from openpyxl.styles import Font

PDF = r'D:\BaiduNetdiskDownload\赠送-雅思阅读分类词汇.pdf.pdf'
OUT_DIR = r'd:/English_learn/notes/雅思词汇'
BASENAME = '雅思阅读分类词汇_extracted'
os.makedirs(OUT_DIR, exist_ok=True)
CSV_PATH = os.path.join(OUT_DIR, BASENAME + '.csv')
XLSX_PATH = os.path.join(OUT_DIR, BASENAME + '.xlsx')

CJK = re.compile(r'[\u4e00-\u9fff]')
CAT = re.compile(r'^第\d+类')
SEC = re.compile(r'^\d+\s*[.．]\s*\d+')
POS_RE = re.compile(r'\s*((?:n|v|vt|vi|adj|adv|prep|conj|pron|num|art|int|aux|abbr)\s*[.．](?:\s*&\s*(?:n|v|vt|vi|adj|adv)\s*[.．])*)')

doc = fitz.open(PDF)
lines = []
for pi, page in enumerate(doc):
    for raw in page.get_text().splitlines():
        s = raw.strip()
        if s:
            lines.append((pi + 1, s))

rows = []
category, topic = '', ''
pending = []
last_header = False
stats = {'cat': 0, 'sec': 0, 'topic_cont': 0, 'entry': 0, 'continued': 0, 'prefix_merged': 0, 'end_pending': 0}


def flush_entry(eng, def_part, pi):
    global stats
    eng = re.sub(r'\s+', ' ', ' '.join(eng)).strip()
    m = POS_RE.search(eng)
    pos = m.group(1).strip() if m else ''
    word = eng[:m.start()].strip() if m else eng
    word = re.sub(r'\s+', ' ', word).strip()
    if m and m.end() < len(eng):
        def_part = eng[m.end():].strip() + def_part
    if word.endswith('['):
        def_part = '[' + def_part
        word = word[:-1].strip()
    mnum = re.search(r'\s+(\d+)\s*$', word)
    if mnum:
        def_part = mnum.group(1) + ' ' + def_part
        word = word[:mnum.start()].strip()
    if not word:
        if rows:
            rows[-1][5] += (' ' + pos if pos else '') + ' ' + def_part.strip()
            stats['continued'] += 1
        return
    rows.append([len(rows) + 1, category, topic, word, pos, def_part.strip(), pi])
    stats['entry'] += 1


for idx, (pi, s) in enumerate(lines):
    if CAT.match(s):
        if pending:
            topic += ' ' + ' '.join(pending)
            stats['topic_cont'] += 1
            pending = []
        category, topic = s, ''
        last_header = True
        stats['cat'] += 1
        continue

    if SEC.match(s):
        if pending:
            topic += ' ' + ' '.join(pending)
            stats['topic_cont'] += 1
            pending = []
        topic = s
        last_header = True
        stats['sec'] += 1
        continue

    m = CJK.search(s)
    if not m:
        if re.search(r'[（）]', s) and rows:
            rows[-1][5] += ' ' + s
            pending = []
            stats['continued'] += 1
        elif last_header:
            topic += ' ' + s
            stats['topic_cont'] += 1
        else:
            pending.append(s)
        continue

    last_header = False
    eng = s[:m.start()].strip()
    def_part = s[m.start():].strip()

    has_latin = bool(re.search(r'[A-Za-z]', eng))
    only_pos = bool(POS_RE.fullmatch(eng))

    if eng.startswith(('（', '(')) and re.search(r'\d{4}', eng):
        if rows:
            rows[-1][5] += ' ' + s
        pending = []
        stats['continued'] += 1
        continue

    if pending and not has_latin:
        flush_entry(pending, s, pi)
        pending = []
    elif re.match(r'^[A-Za-z0-9(]', eng) or only_pos:
        prefix = ' '.join(pending)
        if prefix:
            eng = prefix + ' ' + eng
            stats['prefix_merged'] += 1
        pending = []
        flush_entry([eng], def_part, pi)
    else:
        if pending:
            if rows:
                rows[-1][5] += ' ' + ' '.join(pending)
            pending = []
        if rows:
            rows[-1][5] += ' ' + s
        stats['continued'] += 1

if pending:
    stats['end_pending'] += 1
    if rows:
        rows[-1][5] += ' '.join(pending)

print('lines', len(lines), 'rows', len(rows), 'stats', stats)
print('sample rows:')
for r in rows[:5] + rows[220:223] + rows[-3:]:
    print(' ', r)
print('empty fields', [sum(1 for r in rows if not r[i]) for i in (1, 2, 3, 5)])

with open(CSV_PATH, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['序号', '类别', '主题', '单词', '词性', '释义', '页码'])
    w.writerows(rows)

wb = Workbook()
ws = wb.active
ws.title = '雅思阅读分类词汇'
ws.append(['序号', '类别', '主题', '单词', '词性', '释义', '页码'])
for c in ws[1]:
    c.font = Font(bold=True)
for r in rows:
    ws.append(r)
for col, width in zip('ABCDEFG', [8, 20, 40, 38, 14, 60, 8]):
    ws.column_dimensions[col].width = width
ws.freeze_panes = 'A2'
ws.auto_filter.ref = f'A1:G{ws.max_row}'
wb.save(XLSX_PATH)
print('CSV:', CSV_PATH)
print('XLSX:', XLSX_PATH)
