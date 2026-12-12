import pdfplumber

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")

# 打印前 10 页的完整内容
for pn in range(1, 11):
    page = pdf.pages[pn - 1]
    text = page.extract_text() or ""
    h = page.height
    words = page.extract_words() or []
    last_y = max((w['bottom'] for w in words), default=0)
    print(f"\n=== 第 {pn} 页 ===")
    print(f"  最后文字 Y = {last_y:.0f}pt ({last_y/h*100:.0f}%)")
    print(f"  剩余空白 = {h - last_y:.0f}pt")
    if text.strip():
        print(f"  预览: {text[:150]}")

pdf.close()
