import re, os

# 1. 读取 bib 文件，提取所有条目 key 和 year
bib_path = r'D:\Graduate\a20261212\myrefs.bib'
with open(bib_path, 'r', encoding='utf-8') as f:
    bib_content = f.read()

bib_entries = {}
for m in re.finditer(r'@\w+\{(\w+),([\s\S]*?)\n\}', bib_content):
    key = m.group(1)
    body = m.group(2)
    year_m = re.search(r'year\s*=\s*\{(\d{4})\}', body)
    year = int(year_m.group(1)) if year_m else 0
    journal_m = re.search(r'journal\s*=\s*\{([^}]+)\}', body)
    journal = journal_m.group(1) if journal_m else ""
    title_m = re.search(r'title\s*=\s*\{([^}]+)\}', body)
    title = title_m.group(1)[:60] if title_m else ""
    bib_entries[key] = {'year': year, 'journal': journal, 'title': title}

# 2. 扫描所有 tex 文件，找出被引用的 key
tex_dir = r'D:\Graduate\a20261212'
include_files = ['main.tex'] + [os.path.join('contents', f) for f in os.listdir(os.path.join(tex_dir, 'contents')) if f.endswith('.tex')]

cited_keys = set()
for fname in include_files:
    path = os.path.join(tex_dir, fname)
    if not os.path.exists(path):
        continue
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    # 匹配 \cite{xxx} 或 \parencite{xxx} 等
    for m in re.finditer(r'\\(?:cite|parencite|textcite|nocite)\s*\{([^}]+)\}', content):
        for k in m.group(1).split(','):
            cited_keys.add(k.strip())

# 3. 分类：未引用 + 2023 前 → 需替换；其他 → 保留
print(f"总 bib 条目: {len(bib_entries)}")
print(f"被正文引用: {len(cited_keys)}")
print(f"未引用: {len(bib_entries) - len(cited_keys)}")
print()

pre2023_unused = []
pre2023_used = []
post2023 = []

for key, info in bib_entries.items():
    cited = key in cited_keys
    if info['year'] >= 2023:
        post2023.append(key)
    elif cited:
        pre2023_used.append(key)
    else:
        pre2023_unused.append(key)

print(f"2023+ 年 (保留): {len(post2023)}")
print(f"2023 前 且被引用 (保留): {len(pre2023_used)}")
print(f"2023 前 且未引用 (需替换): {len(pre2023_unused)}")
print()

print("=== 需替换条目 (2023前 + 未引用) ===\n")
for key in pre2023_unused:
    info = bib_entries[key]
    print(f"  [{key}]  {info['year']}  {info['journal'][:35]:35s}  {info['title']}")

print(f"\n=== 2023前 但被引用（可保留，不超过3篇限制）===\n")
for key in pre2023_used:
    info = bib_entries[key]
    print(f"  [{key}]  {info['year']}  {info['journal'][:35]:35s}  {info['title']}")
