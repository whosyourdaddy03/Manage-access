import pdfplumber

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")

# page 37 (图3-1, 图3-2) and page 43 (表3-9/3-10)
for pn in [37, 43, 53]:
    page = pdf.pages[pn - 1]
    text = page.extract_text() or ""
    print(f"\n========== 第 {pn} 页 完整文本 ==========\n")
    print(text[-500:] if len(text) > 500 else text)  # 只看末尾（caption 在底部）

pdf.close()
