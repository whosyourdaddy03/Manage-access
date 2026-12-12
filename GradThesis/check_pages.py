import pdfplumber

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")

# 检查可疑页 42-43
for pn in [42, 43]:
    page = pdf.pages[pn - 1]
    h = page.height
    words = page.extract_words() or []
    
    print(f"\n========== 第 {pn} 页 (page height = {h:.0f}pt) ==========\n")
    
    # 提取全部文本块（按 Y 坐标排序去重）
    seen_y = set()
    blocks = []
    for w in words:
        yb = round(w['top'] / 30) * 30  # 按 30pt 分组
        if yb not in seen_y:
            seen_y.add(yb)
            # 该 Y 附近的所有文本
            chunk = [x['text'] for x in words if abs(x['top'] - w['top']) < 15]
            text = ' '.join(chunk)[:80]
            blocks.append((w['top'], text))
    
    blocks.sort()
    for y, text in blocks:
        print(f"  Y={y:5.0f}pt ({y/h*100:4.0f}%)  {text}")

pdf.close()
