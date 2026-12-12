import pdfplumber

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")

# 看 表3-5 和它后面那段话
for pn in [42, 43, 44]:
    page = pdf.pages[pn - 1]
    text = page.extract_text() or ""
    print(f"\n========== 第 {pn} 页 ==========")
    for line in text.split('\n'):
        if line.strip():
            print(f"  {line[:100]}")

pdf.close()
