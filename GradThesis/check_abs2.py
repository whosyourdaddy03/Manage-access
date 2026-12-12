import pdfplumber, re

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")
print(f"Total pages: {len(pdf.pages)}")

for pn, page in enumerate(pdf.pages, 1):
    text = page.extract_text() or ""
    h = page.height
    
    # 搜各种可能的标记
    if re.search(r'[Aa]bstract|[Kk]eywords|[摘][要]|[关][键][词]', text):
        print(f"\n第 {pn} 页 (高 {h:.0f}pt, 文本 {len(text)} chars):")
        print(f"  内容预览: {text[:200]}")
        # 找关键词行
        for line in text.split('\n'):
            if re.search(r'[Kk]eywords|[关][键][词]', line):
                print(f"  >>> {line[:150]}")

pdf.close()
