import pdfplumber
import re

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")

# 模式：中文图/表标题，出现在图像或表格之后
# 检查逻辑：在一页中如果发现"图 X-X"或"表 X-X"标题，确认该页有对应的 figure/table 内容

issues = []
all_captions = []

for page_num, page in enumerate(pdf.pages, 1):
    text = page.extract_text() or ""
    
    # 找中文标题：图 X-X / 表 X-X
    cn_fig_caps = re.findall(r'图\s*\d+[\-—]\s*\d+', text)
    cn_tab_caps = re.findall(r'表\s*\d+[\-—]\s*\d+', text)
    en_fig_caps = re.findall(r'Fig\.\s*\d+[\-—]\s*\d+', text)
    en_tab_caps = re.findall(r'Tab\.\s*\d+[\-—]\s*\d+', text)
    
    figs = len(cn_fig_caps) + len(en_fig_caps)
    tabs = len(cn_tab_caps) + len(en_tab_caps)
    
    # 检查该页是否有 figure/table 的实际内容迹象
    # 方法：如果有 caption 但该页的图像区域可能没内容
    # 这里用简化逻辑：列出所有 caption 所在页
    if figs > 0 or tabs > 0:
        imgs = page.images
        tables = page.extract_tables()
        
        for cap in cn_fig_caps:
            all_captions.append((page_num, "FIG-CN", cap, f"images={len(imgs)}, tables={len(tables) if tables else 0}"))
        for cap in cn_tab_caps:
            all_captions.append((page_num, "TAB-CN", cap, f"images={len(imgs)}, tables={len(tables) if tables else 0}"))

print(f"共 {len(all_captions)} 个图表标题：\n")
for pnum, kind, cap, info in all_captions:
    print(f"  第 {pnum:3d} 页 [{kind}] {cap:15s}  ({info})")

# 特殊检查：标题是否单独出现在某页（只有 caption 没有 figure/table 内容）
print("\n\n=== 潜在问题：标题所在页图像/表格内容为 0 的情况 ===")
for pnum, page in enumerate(pdf.pages, 1):
    text = page.extract_text() or ""
    has_cap = bool(re.search(r'(图|表|Fig\.|Tab\.)\s*\d+[\-—]\s*\d+', text))
    imgs = len(page.images)
    tables = page.extract_tables() or []
    tab_cnt = len(tables)
    if has_cap and imgs == 0 and tab_cnt == 0:
        # 可能是 caption 跟内容不在同页
        print(f"  [疑似] 第 {pnum} 页有 caption 但 images={imgs}, tables={tab_cnt}")
        print(f"         文本片段: {re.search(r'.{0,30}(图|表|Fig\.|Tab\.)\\s*\\d+[\\-—]\\s*\\d+.{0,30}', text).group()}")

pdf.close()
print("\n检查完毕。")
