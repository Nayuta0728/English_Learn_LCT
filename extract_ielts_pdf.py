import fitz, re, csv, os, sys
from openpyxl import Workbook
from openpyxl.styles import Font

# 用法: python extract_ielts_pdf.py [PDF路径] [输出目录] [文件名前缀]
PDF = sys.argv[1] if len(sys.argv) > 1 else r'D:\BaiduNetdiskDownload\雅思词汇全部9400词-顺序版.pdf'
OUT_DIR = sys.argv[2] if len(sys.argv) > 2 else r'd:/English_learn'
BASENAME = sys.argv[3] if len(sys.argv) > 3 else '雅思词汇9400_extracted'
os.makedirs(OUT_DIR, exist_ok=True)
CSV_PATH = os.path.join(OUT_DIR, BASENAME + '.csv')
XLSX_PATH = os.path.join(OUT_DIR, BASENAME + '.xlsx')

IPA = set('əɪæɑɔʊʧʤʔθðʃʒŋːˈˌɜʌɛɒɐeɪaɪɔɪaʊoʊɪəeəʊə')
IPA_START = re.compile(r'[əɪæɑɔʊʧʤʔθðʃʒŋːˈˌɜʌɛɒɐ\[]')
POS = re.compile(r'(?:(?:adj|adv|vt|vi|prep|aux|conj|pron|num|art|int|interj|n|v|a|ad)\.|\(缩\)|（缩）)')
MERGE_DIGIT = re.compile(r'[A-Za-z0-9]')

doc = fitz.open(PDF)
lines = []
for pi, page in enumerate(doc):
    for raw in page.get_text().splitlines():
        s = raw.strip()
        if s:
            lines.append((pi + 1, s))

blocks, cur, expected = [], None, 1
for pi, ln in lines:
    if re.fullmatch(r'\d+', ln) and int(ln) == expected:
        if cur:
            blocks.append(cur)
        cur = {'no': expected, 'page': pi, 'lines': []}
        expected += 1
    elif cur:
        cur['lines'].append(ln)
if cur:
    blocks.append(cur)


def join_body(parts):
    out = ''
    for seg in parts:
        if out and MERGE_DIGIT.match(out[-1]) and MERGE_DIGIT.match(seg[0]):
            out += ' '
        out += seg
    return out.strip()


def split_merged(s):
    pm = POS.search(s)
    pos_start = pm.start() if pm else len(s)
    region = s[:pos_start].rstrip()
    tokens = list(re.finditer(r'\S+', region))
    boundary = None
    for tm in tokens:
        m = IPA_START.search(tm.group())
        if not m:
            continue
        if len(tokens) == 1:
            boundary = tm.start() + m.start()
        elif m.start() == 0:
            boundary = tm.start()
        elif tm.group()[m.start() - 1].isascii() and tm.group()[m.start() - 1].isalpha() and (
                m.group() not in ('ˈ', 'ˌ', '[') or (m.start() <= 2 and tm.group()[m.start() - 1].islower())):
            boundary = tm.start()
        else:
            boundary = tm.start() + m.start()
        break
    if boundary is None:
        boundary = len(region)
    return region[:boundary].strip(), region[boundary:].strip(), s[pos_start:].strip()


rows = []
special = []
no_ipa_lines = []
for b in blocks:
    ls = b['lines']
    if len(ls) >= 3 and ls[1] not in () and not IPA_START.search(ls[1]) and not POS.search(ls[1]):
        no_ipa_lines.append((b['no'], ls[:3]))
    if len(ls) >= 3 and (IPA_START.search(ls[0]) or POS.search(ls[0])):
        special.append(('word_contains_ipa', b['no'], ls[:4]))
        word, ipa, definition = split_merged(join_body(ls))
    elif len(ls) >= 3 and not (IPA_START.search(ls[1]) or ls[1].startswith('[') or re.match(r'^[a-z][a-z. ]+$', ls[1])):
        special.append(('odd_ipa_line', b['no'], ls[:4]))
        word, ipa, definition = ls[0], ls[1], join_body(ls[2:])
    elif len(ls) >= 3:
        word, ipa, definition = ls[0], ls[1], join_body(ls[2:])
    else:
        joined = join_body(ls)
        word, ipa, definition = split_merged(joined)
        special.append(('short_block', b['no'], [joined, word, ipa, definition]))
    rows.append([b['no'], word, ipa, definition, b['page']])

print('blocks:', len(blocks))
print('special blocks:', len(special))
for x in special:
    print(' ', x)
print('odd ipa-line candidates:', len(no_ipa_lines))
for x in no_ipa_lines[:30]:
    print(' ', x)
print('empty word:', sum(1 for r in rows if not r[1]))
print('empty ipa:', sum(1 for r in rows if not r[2]))
print('empty definition:', sum(1 for r in rows if not r[3]))
print('sample rows:')
for r in rows[:5] + rows[20:23] + rows[-3:]:
    print(' ', r)

with open(CSV_PATH, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.writer(f)
    w.writerow(['序号', '单词', '音标', '释义', '页码'])
    w.writerows(rows)

wb = Workbook()
ws = wb.active
ws.title = '雅思词汇'
ws.append(['序号', '单词', '音标', '释义', '页码'])
for c in ws[1]:
    c.font = Font(bold=True)
for r in rows:
    ws.append(r)
for col, width in zip('ABCDE', [8, 26, 26, 80, 8]):
    ws.column_dimensions[col].width = width
ws.freeze_panes = 'A2'
ws.auto_filter.ref = f'A1:E{ws.max_row}'
wb.save(XLSX_PATH)
print('CSV:', CSV_PATH)
print('XLSX:', XLSX_PATH)
