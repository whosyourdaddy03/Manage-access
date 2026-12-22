"""找出 PDF 中所有空白页（文字极少或完全空白）"""
import pymupdf

doc = pymupdf.open(r"D:\Code\Manage-access\GradThesis\main.pdf")
print(f"总页数: {doc.page_count}")
print()

for pn in range(doc.page_count):
    page = doc[pn]
    text = page.get_text().strip()
    # 提取所有文字
    blocks = page.get_text("dict")["blocks"]
    text_items = []
    for block in blocks:
        if block["type"] != 0: continue
        for line in block.get("lines", []):
            line_text = ""
            for span in line.get("spans", []):
                line_text += span.get("text", "")
            line_text = line_text.strip()
            if line_text:
                text_items.append(line_text)
    
    full_text = " ".join(text_items)
    char_count = len(full_text)
    
    # 判断是否为空白页（少于10个字符，或者只有页码）
    is_blank = char_count < 15
    
    if is_blank or pn >= 8:
        print(f"第{pn+1:2d}页: {char_count:5d}字符  {'⚠️ 空白页' if is_blank else ''}")
        if is_blank:
            print(f"   内容: {full_text[:80]!r}")

doc.close()
