import re
path = r'd:/English_learn/notes/其它图书笔记/vocabulary.md'
lines = open(path, encoding='utf-8').readlines()

trans = {
22: '杨振宁在接受《新闻日报》采访时说，他怀疑物理学家是否终能就一个万物理论达成共识（汇聚于同一理论）。',
23: '他说，自然极为微妙。我却认为，自然物质的深奥程度是人类所无法洞悉的，因为说到底，我们充其量只拥有大约一千亿个神经元。',
}

# 仅处理 9-05 段
start = next(i for i, l in enumerate(lines) if l.startswith('## 2026-09-05'))
end = len(lines)
for i in range(start + 1, len(lines)):
    if lines[i].startswith('## ') and not lines[i].startswith('## 2026-09-05'):
        end = i
        break
seg = lines[start:end]

# 段内所有 "### 例句N" 索引
idxs = [(i, int(re.match(r'### 例句(\d+)', l).group(1))) for i, l in enumerate(seg) if re.match(r'### 例句(\d+)', l)]
idxs.append((len(seg), None))

for b in range(len(idxs) - 2, -1, -1):
    bi, num = idxs[b]
    if num not in trans:
        continue
    block_end = idxs[b + 1][0]
    seg = seg[:block_end] + ['\n例句翻译：' + trans[num] + '\n\n'] + seg[block_end:]

lines = lines[:start] + seg + lines[end:]
open(path, 'w', encoding='utf-8').writelines(lines)
print('done')
