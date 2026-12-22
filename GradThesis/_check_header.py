"""检查第5、6、7页的页眉内容"""
import pymupdf

doc = pymupdf.open(r"D:\Code\Manage-access\GradThesis\main.pdf")
for pn in [4, 5, 6]:  # 0-indexed, 第5、6、7页
    page = doc[pn]
    # 提取页眉区域（顶部 80pt 内）
    blocks = page.get_text("dict")["blocks"]
    header_texts = []
    for block in blocks:
        if block["type"] != 0: continue
        for line in block.get("lines", []):
            for span in line.get("spans", []):
                y = span["bbox"][1]
                if y < 80:  # 页眉区域
                    t = span.get("text", "").strip()
                    if t:
                        header_texts.append((y, t))
    
    print(f"第{pn+1}页 页眉:")
    for y, t in sorted(header_texts):
        print(f"  y={y:.1f}: {t!r}")
    print()

doc.close()
