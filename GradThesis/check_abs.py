import pdfplumber

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")
print(f"Total pages: {len(pdf.pages)}")

# 找英文摘要和关键词
for pn, page in enumerate(pdf.pages, 1):
    text = page.extract_text() or ""
    words = page.extract_words() or []
    h = page.height
    
    # 找 Abstract 和 Keywords
    has_abstract = any('Abstract' in (w['text'] or '') for w in words)
    has_keywords = any('Keywords' in (w['text'] or '') for w in words)
    
    if has_abstract or has_keywords:
        # 找这些词的位置
        ab_y = [w['top'] for w in words if 'Abstract' in w['text']]
        kw_y = [w['top'] for w in words if 'Keywords' in w['text']]
        
        print(f"\n第 {pn} 页 (高 {h:.0f}pt):")
        print(f"  文本长度: {len(text)} chars")
        if ab_y:
            print(f"  Abstract 起始 Y = {min(ab_y):.0f}pt ({min(ab_y)/h*100:.0f}%)")
        if kw_y:
            print(f"  Keywords 起始 Y = {min(kw_y):.0f}pt ({min(kw_y)/h*100:.0f}%)")
        
        # 页尾最后文字位置
        if words:
            last_y = max(w['bottom'] for w in words)
            print(f"  最后文字 Y = {last_y:.0f}pt ({last_y/h*100:.0f}%)")
            print(f"  剩余空白 = {h-last_y:.0f}pt")

pdf.close()
