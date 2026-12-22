"""查看低字符数页的具体内容"""
import pymupdf

doc = pymupdf.open(r"D:\Code\Manage-access\GradThesis\main.pdf")
targets = [16, 26, 49, 74, 83, 84, 85]

for pn in targets:
    page = doc[pn - 1]  # 0-indexed
    text = page.get_text().strip()
    print(f"===== 第{pn}页 =====")
    print(text[:300])
    print()

doc.close()
