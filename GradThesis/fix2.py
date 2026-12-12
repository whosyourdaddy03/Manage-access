import re, os

base = r'D:\Graduate\a20261212\contents'
files = ['chap2.tex', 'chap3.tex', 'chap4.tex', 'chap5.tex']

# 更宽松的匹配：允许 caption 内容中有嵌套的 { }
# 用更简单的方法：逐行检查，找 \caption 后面是否跟 \caption[]

for fname in files:
    path = os.path.join(base, fname)
    with open(path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    new_lines = []
    i = 0
    n = len(lines)
    changed = 0
    
    while i < n:
        line = lines[i]
        # 找到 \caption{...} 行
        m1 = re.match(r'^(\s*)\\caption\{(.+?)\}\s*$', line)
        if m1 and i + 1 < n:
            # 下一行是不是 \caption[]{...}
            m2 = re.match(r'^(\s*)\\caption\[\]\{(.+?)\}\s*$', lines[i+1])
            if m2:
                indent = m1.group(1)
                cn = m1.group(2).strip()
                en = m2.group(2).strip()
                # 用 bicaption 替换
                new_lines.append(f'{indent}\\bicaption{{{cn}}}{{{en}}}\n')
                i += 2
                changed += 1
                continue
        
        new_lines.append(line)
        i += 1
    
    if changed > 0:
        with open(path, 'w', encoding='utf-8') as f:
            f.writelines(new_lines)
        print(f"OK: {fname} - {changed} fixed")
    else:
        print(f"OK: {fname} - nothing to fix")
