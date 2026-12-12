import pdfplumber

pdf = pdfplumber.open(r'D:\Graduate\a20261212\main.pdf')
page = pdf.pages[4]  # page 5

# 提取 Y=250~320 区间的所有对象（论文题目区域）
print("=== 论文题目区域 (Y 240-330pt) ===")
chars = page.chars
lines = page.lines

# 按 Y 分组显示文字
from collections import defaultdict
rows = defaultdict(list)
for c in chars:
    if 240 < c['top'] < 330:
        rows[round(c['top'])].append((c['x0'], c['text']))

for y in sorted(rows.keys()):
    items = sorted(rows[y])
    text = ''.join(t for _, t in items)
    xs = [f"{x:5.0f}" for x, _ in items[:6]]
    print(f"  Y={y:4d}pt  x=[{' '.join(xs)}]  {text}")

print("\n=== 该区域的下划线 ===")
for l in lines:
    if 250 < l['top'] < 330:
        print(f"  line: ({l['x0']:.0f},{l['top']:.0f})-({l['x1']:.0f},{l['bottom']:.0f})")

pdf.close()
