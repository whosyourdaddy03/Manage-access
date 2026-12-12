import pdfplumber

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")

# 第 5 页完整内容
page = pdf.pages[4]  # index 4 = p5
text = page.extract_text() or ""
words = page.extract_words() or []
h = page.height

# 按 Y 坐标排序的所有文字块
sorted_words = sorted(words, key=lambda w: w['top'])
last_y = sorted_words[-1]['bottom'] if sorted_words else 0
print(f"第 5 页 ABSTRACT:")
print(f"  页高 = {h:.0f}pt, 最后文字 Y = {last_y:.0f}pt, 剩余 = {h - last_y:.0f}pt")
print(f"\n完整内容:\n{text}")

pdf.close()
