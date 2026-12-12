import pdfplumber

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")
print(f"总页数: {len(pdf.pages)}\n")

# 找有 ABSTRACT 或 Keywords 的页
for pn in range(1, min(20, len(pdf.pages) + 1)):
    page = pdf.pages[pn - 1]
    text = page.extract_text() or ""
    words = page.extract_words() or []
    h = page.height
    last_y = max((w['bottom'] for w in words), default=0)
    
    if 'ABSTRACT' in text.upper() or 'KEYWORDS' in text.upper() or 'KeyWords' in text:
        kw_in = 'KeyWords' in text
        ab_in = 'ABSTRACT' in text.upper()
        tag = ""
        if ab_in and kw_in: tag = "  <<< ABSTRACT + KeyWords 同页！"
        elif ab_in: tag = "  (仅 ABSTRACT)"
        elif kw_in: tag = "  (仅 KeyWords)"
        print(f"第 {pn:2d}页: 最后文字Y={last_y:.0f}pt 剩余空白={h-last_y:.0f}pt{tag}")
        # 显示末尾
        tail = text[-200:]
        print(f"  末尾: {tail[:120]}\n")

pdf.close()
