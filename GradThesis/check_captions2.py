import pdfplumber
import re

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")

issues = []

for page_num, page in enumerate(pdf.pages, 1):
    h = page.height
    texts = page.extract_words() or []
    
    # 按 Y 坐标分组检测 caption
    cap_items = []
    for t in texts:
        txt = t['text']
        if re.match(r'^(图|表|Fig\.|Tab\.)', txt):
            # 把相邻的词拼起来
            cap_items.append((t['top'], txt, t['bottom']))
    
    if not cap_items:
        continue
    
    # 该页有 caption 时，检查页面上半/下半部分是否有图像
    # pdfplumber page.images 检测矢量 PDF 不准
    # 改用：如果 caption 在页面顶部 (y < 100) 且上一页有 figure，可能是跨页
    
    for y_top, txt, y_bot in cap_items:
        # caption 紧贴页面顶部（可能 figure 在上一页底部）
        if y_top < 50:
            issues.append((page_num, "TOP", y_top, txt, "caption near top - figure may be on prev page"))
        # caption 紧贴页面底部
        if h - y_bot < 50:
            issues.append((page_num, "BOTTOM", y_bot, txt, "caption near bottom - figure may be on next page"))

print("=== Caption 位置异常检测 ===\n")
if issues:
    for pnum, pos, y, txt, msg in issues:
        print(f"第 {pnum:3d} 页 [{pos:7s}] y={y:.1f}  {txt:20s}  ← {msg}")
else:
    print("未发现 caption 紧贴页边的情况")

# 更精确检查：逐页打印 caption 所在 Y 坐标 + 页面是否有 images
print("\n\n=== 每页 Caption Y 坐标详情 ===\n")
for page_num, page in enumerate(pdf.pages, 1):
    h = page.height
    text = page.extract_text() or ""
    if not re.search(r'(图|表|Fig\.|Tab\.)\s*\d+[\-—]\s*\d+', text):
        continue
    
    words = page.extract_words() or []
    caps = [(w['top'], w['text']) for w in words if re.match(r'^(图|表|Fig\.|Tab\.)', w['text'])]
    imgs = len(page.images)
    
    for y, t in caps:
        pct = y / h * 100
        print(f"第 {page_num:3d} 页  页面高={h:.0f}pt  caption Y={y:.0f}pt ({pct:.0f}%)  images={imgs}  [{t}]")

pdf.close()
