import fitz  # PyMuPDF

pdf = fitz.open(r'D:\Graduate\a20261212\main.pdf')
page = pdf[4]  # page 5

# 找下划线：搜索 "论文题目" 附近的矩形
text = page.get_text("text")
print(f"=== 第 5 页 ===")

# 找下划线矩形 (line type 或 rect)
drawings = page.get_drawings()
title_y_range = (90, 115)  # pt from bottom
for d in drawings:
    if 'rect' in d:
        r = d['rect']
        # 只显示在标题区域附近的矩形
        if r.y0 > 200 and r.y1 < 320:
            print(f"  rect: ({r.x0:.0f},{r.y0:.0f})-({r.x1:.0f},{r.y1:.0f})  color={d.get('color', 'N/A')}")
    if 'lines' in d:
        for line in d['lines']:
            if line[0].y > 200 and line[0].y < 320:
                print(f"  line: ({line[0].x:.0f},{line[0].y:.0f})-({line[1].x:.0f},{line[1].y:.0f})  color={d.get('color', 'N/A')}")

pdf.close()
print("\nDone.")
