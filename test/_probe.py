import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
text = open('test/sample_2pages.txt', encoding='utf-8').read()
lines = text.splitlines()
print('Line count:', len(lines))
# 检查"乱码"行实际含哪些 Unicode 区段
cjk_re = re.compile(r"[\u3000-\u9fff\uff00-\uffef\u3040-\u30ff]")
sample_idxs = [3, 7, 60, 61, 62, 63, 64, 68, 73, 74]
for i in sample_idxs:
    if i < len(lines):
        s = lines[i].strip()
        if s:
            cps = [f'U+{ord(c):04X}' for c in s[:12]]
            has_cjk = bool(cjk_re.search(s))
            n_letter = len(re.findall(r'[A-Za-z]', s))
            print(f'L{i} [{len(s)}] has_CJK={has_cjk} n_letter={n_letter} ratio_letter={n_letter/len(s):.2f}')
            print(f'   text: {s[:60]!r}')
            print(f'   cps:  {cps}')
            print()
