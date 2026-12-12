import re, os

# 把 \caption{中文}\caption[]{英文} 改成 \bicaption{中文}{英文}

base = r'D:\Graduate\a20261212\contents'
files = ['chap2.tex', 'chap3.tex', 'chap4.tex', 'chap5.tex']

pattern = re.compile(
    r'\\caption\{([^{}]+)\}\s*\n\s*\\caption\[\]\{([^{}]+)\}',
    re.MULTILINE
)

total = 0
for fname in files:
    path = os.path.join(base, fname)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    def replacer(m):
        cn = m.group(1).strip()
        en = m.group(2).strip()
        return f'\\bicaption{{{cn}}}{{{en}}}'
    
    new_content, n = pattern.subn(replacer, content)
    if n > 0:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"OK: {fname} - {n} captions converted")
        total += n
    else:
        print(f"SKIP: {fname}")

print(f"\nTotal converted: {total}")
