import pdfplumber, re

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")

# 收集所有 caption 的编号
fig_cn = {}  # 中文图编号 -> page
fig_en = {}  # 英文 Fig. 编号 -> page
tab_cn = {}  # 中文表编号 -> page
tab_en = {}  # 英文 Tab. 编号 -> page

for pn, page in enumerate(pdf.pages, 1):
    text = page.extract_text() or ""
    
    # 匹配编号
    for m in re.finditer(r'图\s*(\d+)[\-—]\s*(\d+)', text):
        num = f"{m.group(1)}-{m.group(2)}"
        if num not in fig_cn:
            fig_cn[num] = pn
    for m in re.finditer(r'Fig\.\s*(\d+)[\-—]\s*(\d+)', text):
        num = f"{m.group(1)}-{m.group(2)}"
        if num not in fig_en:
            fig_en[num] = pn
    for m in re.finditer(r'表\s*(\d+)[\-—]\s*(\d+)', text):
        num = f"{m.group(1)}-{m.group(2)}"
        if num not in tab_cn:
            tab_cn[num] = pn
    for m in re.finditer(r'Tab\.\s*(\d+)[\-—]\s*(\d+)', text):
        num = f"{m.group(1)}-{m.group(2)}"
        if num not in tab_en:
            tab_en[num] = pn

print("=== 图编号对比 ===\n")
for num in sorted(set(list(fig_cn.keys()) + list(fig_en.keys()))):
    cn_p = fig_cn.get(num, "—")
    en_p = fig_en.get(num, "—")
    match = "✅" if cn_p == en_p else "❌ 不匹配!"
    print(f"  图 {num}: 中文=第{cn_p}页  Fig.=第{en_p}页  {match}")

print("\n=== 表编号对比 ===\n")
for num in sorted(set(list(tab_cn.keys()) + list(tab_en.keys()))):
    cn_p = tab_cn.get(num, "—")
    en_p = tab_en.get(num, "—")
    match = "✅" if cn_p == en_p else "❌ 不匹配!"
    print(f"  表 {num}: 中文=第{cn_p}页  Tab.=第{en_p}页  {match}")

# 额外：检查同页中中文和英文 caption 编号是否一致
print("\n=== 同页中英 caption 编号是否一致 ===\n")
for pn, page in enumerate(pdf.pages, 1):
    text = page.extract_text() or ""
    cn_nums = re.findall(r'(?:图|表)\s*(\d+)[\-—]\s*(\d+)', text)
    en_nums = re.findall(r'(?:Fig\.|Tab\.)\s*(\d+)[\-—]\s*(\d+)', text)
    cn_set = set(f"{a}-{b}" for a,b in cn_nums)
    en_set = set(f"{a}-{b}" for a,b in en_nums)
    cn_set = {x for x in cn_set if len(x) < 10}  # 过滤误匹配
    en_set = {x for x in en_set if len(x) < 10}
    if cn_set and en_set:
        # 中英都有 caption
        only_cn = cn_set - en_set
        only_en = en_set - cn_set
        if only_cn or only_en:
            print(f"  第{pn}页: 中文独={only_cn}  英文独={only_en}  ❌")
pdf.close()
