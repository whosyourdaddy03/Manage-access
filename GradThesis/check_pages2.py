import pdfplumber

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")
print(f"总页数: {len(pdf.pages)}")
print()

# 检查前 10 页
for pn in range(1, 11):
    page = pdf.pages[pn - 1]
    text = page.extract_text() or ""
    words = page.extract_words() or []
    h = page.height
    last_y = max((w['bottom'] for w in words), default=0)
    gap = h - last_y
    is_empty = len(words) < 3
    mark = " [空白页]" if is_empty else ""
    print(f"第 {pn:2d}页: 剩余空白 {gap:5.0f}pt  内容长度 {len(text):4d} chars{mark}")

pdf.close()
