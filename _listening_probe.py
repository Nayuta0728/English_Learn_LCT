import fitz, re
from collections import Counter
p = r'D:\BaiduNetdiskDownload\赠送-雅思听力分类词汇.pdf'
doc = fitz.open(p)
lines = []
for pi, page in enumerate(doc):
    for raw in page.get_text().splitlines():
        s = raw.strip()
        if s:
            lines.append((pi + 1, s))

NUM = re.compile(r'^\d+\.?\s*')
SCENE = re.compile(r'^★.*场景|^场景')
POINT = re.compile(r'^考点|^易混|^⽐较|^比较')
CJK = re.compile(r'[\u4e00-\u9fff\u3400-\u4dbf]')
IPA = re.compile(r'\[[^\]]+\]')
POS = re.compile(r'\((n|v|vt|vi|adj|adv|np|vp|advp|adjp|prep|pron|conj|num|int|phrase|prase)\.\)')

counts = Counter()
samples = {}
for pi, s in lines:
    if SCENE.match(s):
        k = 'scene'
    elif POINT.match(s):
        k = 'point'
    elif NUM.match(s) and IPA.search(s):
        k = 'numbered_entry'
    elif NUM.match(s):
        k = 'number_only'
    elif IPA.search(s):
        k = 'entry_no_num'
    elif CJK.search(s):
        k = 'chinese_other'
    else:
        k = 'other'
    counts[k] += 1
    samples.setdefault(k, [])
    if len(samples[k]) < 10:
        samples[k].append((pi, s))

print('lines', len(lines), 'counts', counts)
for k, v in samples.items():
    print('\n===', k)
    for x in v:
        print(' ', x)

# 单独的数字行（序号独占一行）
numonly = [(i, pi, s) for i, (pi, s) in enumerate(lines) if re.fullmatch(r'\d+\.?', s)]
print('\nnumber-only lines', len(numonly), 'sample', numonly[:15])
# 序号后接词条的情况
print('\nlines starting with digits (all):', sum(1 for _, s in lines if re.match(r'^\d', s)))
