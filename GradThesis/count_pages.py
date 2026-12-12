import pdfplumber
import re

pdf = pdfplumber.open(r'D:\Graduate\a20261212\main.pdf')
total = len(pdf.pages)

for i, page in enumerate(pdf.pages):
    text = page.extract_text() or ""
    pn = i + 1
    
    # 只看页面顶部（章节标题通常在顶部）
    lines = text.split('\n')[:5]
    top_text = '\n'.join(lines)
    
    marker = ""
    if re.search(r'^\s*1\s*绪论', top_text, re.MULTILINE) or re.search(r'^\s*1\s*引言', top_text, re.MULTILINE):
        marker = "★★ 正文第1章"
    elif re.search(r'^\s*6\s*总结', top_text, re.MULTILINE) or re.search(r'^\s*6\s*结论', top_text, re.MULTILINE):
        marker = "★★ 正文最后一章"
    elif '参考文献' in top_text and '目录' not in top_text:
        marker = "★ 参考文献"
    elif '致 谢' in top_text or (top_text.strip().startswith('致谢') and len(top_text.strip()) < 20):
        marker = "★ 致谢"
    
    if marker:
        print(f"  第 {pn:3d} 页: {marker}")

print(f"\nPDF 总页数: {total}")
pdf.close()
