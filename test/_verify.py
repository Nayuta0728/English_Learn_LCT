import os
from pypdf import PdfReader

files = [
    r"D:\BaiduNetdiskDownload\英文文摘\原文_可复制版\英语文摘2026年2月微AE578AE578_可复制.pdf",
    r"D:\BaiduNetdiskDownload\英文文摘\原文_可复制版\英语文摘2026年3月微AE578AE578_可复制.pdf",
]
for f in files:
    sz = os.path.getsize(f) / 1024 / 1024
    r = PdfReader(f)
    n = len(r.pages)
    empties = [i + 1 for i in range(n) if len(r.pages[i].extract_text() or "") < 5]
    samples = {i: len(r.pages[i].extract_text() or "") for i in [0, n // 4, n // 2, n - 1]}
    none_str = "无" if not empties else empties
    print(os.path.basename(f))
    print("  大小: %.1f MB, 页数: %d" % (sz, n))
    print("  抽样文本长度(页:字符数):", samples)
    print("  无文字层页:", none_str)
    print()
