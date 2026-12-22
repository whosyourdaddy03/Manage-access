"""检查每页的页眉和页码，找出缺少空白页的位置"""
import pymupdf

doc = pymupdf.open(r"D:\Code\Manage-access\GradThesis\main.pdf")
print(f"总页数: {doc.page_count}")
print()
print(f"{'页':>3} | {'页码':>5} | {'页眉':<30} | 内容预览")
print("-" * 90)

for pn in range(doc.page_count):
    page = doc[pn]
    blocks = page.get_text("dict")["blocks"]
    
    header = ""
    footer = ""
    preview = ""
    
    for block in blocks:
        if block["type"] != 0: continue
        for line in block.get("lines", []):
            line_text = ""
            for span in line.get("spans", []):
                y = span["bbox"][1]
                line_text += span.get("text", "")
            line_text = line_text.strip()
            if not line_text: continue
            
            y = span["bbox"][1]
            if y < 80:
                header = line_text
            elif y > 780:
                footer = line_text
            elif not preview:
                preview = line_text[:30]
    
    # 奇偶页判断
    parity = "奇" if (pn + 1) % 2 == 1 else "偶"
    print(f"{pn+1:3d} | {parity}{footer:>4} | {header:<30} | {preview}")

doc.close()
