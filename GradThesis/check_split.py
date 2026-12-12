import pdfplumber

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")

for pn in [26, 27, 54, 55, 65, 66]:
    page = pdf.pages[pn - 1]
    h = page.height
    text = page.extract_text() or ""
    words = page.extract_words() or []
    
    print(f"\n========== 第 {pn} 页 (高 {h:.0f}pt) ==========")
    print(f"  总文本长度: {len(text)} 字符")
    
    # 找 caption 关键词
    for w in words:
        t = w['text'].strip()
        if ('图' in t or '表' in t or 'Fig' in t or 'Tab' in t or 'bicaption' in t.lower()):
            y = w['top']
            print(f"  Y={y:5.0f}pt ({y/h*100:4.0f}%)  {t[:50]}")

pdf.close()
