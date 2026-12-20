import fitz, re
p = r'D:\BaiduNetdiskDownload\赠送-雅思听力分类词汇.pdf'
doc = fitz.open(p)
lines = []
for pi, page in enumerate(doc):
    for raw in page.get_text().splitlines():
        s = raw.strip()
        if s:
            lines.append((pi + 1, s))

CJK = re.compile(r'[\u4e00-\u9fff\u3400-\u4dbf]')
IPA = re.compile(r'\[[^\]]+\]')
NUM = re.compile(r'^\d+\.?\s*')
SCENE = re.compile(r'^★.*场景|^场景词汇$')
POINT = re.compile(r'^考点|^易混|^⽐较|^比较')
# 纯英文无音标无中文
print('=== all "other" lines (no cjk, no ipa, not num/scene/point) ===')
for i, (pi, s) in enumerate(lines):
    if CJK.search(s) or IPA.search(s) or NUM.match(s) or SCENE.match(s) or POINT.match(s):
        continue
    print(i, pi, repr(s))

print('\n=== lines with IPA but no leading number ===')
for i, (pi, s) in enumerate(lines):
    if IPA.search(s) and not NUM.match(s) and not SCENE.match(s) and not POINT.match(s):
        print(i, pi, repr(s))

print('\n=== numbered entries spanning: next line starts with (pos) or ipa ===')
for i, (pi, s) in enumerate(lines):
    if not (NUM.match(s) and IPA.search(s)):
        continue
    if i + 1 < len(lines) and re.match(r'^(\([a-z]+\.\)|\[)', lines[i+1][1]):
        print(i, pi, repr(s), '|| NEXT', repr(lines[i+1][1]))
