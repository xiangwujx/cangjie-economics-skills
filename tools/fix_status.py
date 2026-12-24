import os, re

root = r'C:\cj\econ'
books = os.path.join(root, 'books')
actual = {}
for name in os.listdir(books):
    p = os.path.join(books, name)
    if not os.path.isdir(p):
        continue
    m = re.match(r'^(p\d{3})-', name)
    if not m:
        continue
    sd = os.path.join(p, 'skills')
    n = 0
    if os.path.isdir(sd):
        for s in os.listdir(sd):
            if os.path.isfile(os.path.join(sd, s, 'SKILL.md')):
                n += 1
    actual[m.group(1)] = (name, n)

readme = os.path.join(root, 'README.md')
lines = open(readme, encoding='utf-8').read().split('\n')
pat = re.compile(r'^\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*`(?:books/)?([^`]+?)/?`\s*\|$')
out, changed = [], 0
for ln in lines:
    m = pat.match(ln)
    if not m:
        out.append(ln)
        continue
    no, title, status, d = m.groups()
    idx = 'p%03d' % int(no)
    if idx in actual:
        name, n = actual[idx]
        ns = ('已蒸馏 %d 张' % n) if n else '待蒸馏'
        new = '| %s | %s | %s | `books/%s/` |' % (no, title, ns, name)
    else:
        new = ln
    if new != ln:
        changed += 1
    out.append(new)

open(readme, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
total = sum(n for _, n in actual.values())
print('rows changed:', changed)
print('remaining 待蒸馏:', sum(1 for l in out if '待蒸馏' in l))
print('books with cards:', sum(1 for _, n in actual.values() if n), '/', len(actual), 'sum cards:', total)
