# -*- coding: utf-8 -*-
"""找出 chap2.tex 中所有整段被 { } 包裹的位置"""
import re

with open(r'D:\Code\Manage-access\GradThesis\contents\chap2.tex', 'r', encoding='utf-8', errors='ignore') as f:
    lines = f.readlines()

# 找出以 "{" 开头、以 "}" 结尾、且中间是普通文本（非命令）的行
count = 0
for i, line in enumerate(lines, 1):
    stripped = line.rstrip('\n\r')
    # 跳过命令行、空行
    if stripped.startswith('\\') or stripped == '' or stripped.startswith('%'):
        continue
    # 跳过表格行等
    if '&' in stripped or '\\begin' in stripped or '\\end' in stripped:
        continue
    # 检查是否被裸花括号包裹
    if stripped.startswith('{') and stripped.endswith('}'):
        # 排除内联公式、cite、ref 等
        inner = stripped[1:-1]
        if inner.strip() and not inner.strip().startswith('\\'):
            print(f'  L{i:>3}: {{...}} 包裹 — {inner[:60]}')
            count += 1

print(f'\n共 {count} 处整段被 {{}} 包裹')
