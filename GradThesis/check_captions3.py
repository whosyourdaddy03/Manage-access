import pdfplumber, re

pdf = pdfplumber.open(r"D:\Graduate\a20261212\main.pdf")

# 精确匹配 caption 行（完整格式）
cap_pattern = re.compile(r'^(图|表|Fig\.|Tab\.)\s*\d+[\-—]\s*\d+.*$')

results = []

for pn, page in enumerate(pdf.pages, 1):
    h = page.height
    blocks = page.extract_words(keep_blank_chars=False) or []
    
    # 找出真正的 caption（匹配图/表 X-X 格式的完整词）
    caps = []
    for w in blocks:
        t = w['text'].strip()
        if re.match(r'^(图|表|Fig\.|Tab\.)\s*\d+[\-—]\s*\d+', t):
            caps.append((w['top'], t, w['bottom']))
    
    for y, t, yb in caps:
        is_fig = t[0] == '图' or t.startswith('Fig')
        is_tab = t[0] == '表' or t.startswith('Tab')
        results.append({
            'page': pn, 'type': 'FIG' if is_fig else 'TAB',
            'caption': t[:20], 'y_top': y, 'y_bot': yb, 'page_h': h,
            'y_pct_top': y/h*100, 'y_pct_bot': yb/h*100
        })

# 分析
print("=== Caption 位置分析 ===\n")
for r in results:
    mark = ""
    # 表格 caption 应在页面上半部（caption 在表格上方）
    if r['type'] == 'TAB' and r['y_pct_top'] > 70:
        mark = " ⚠️ 表格 caption 太靠下"
    # 图 caption 应在页面下半部（caption 在图下方）
    if r['type'] == 'FIG' and r['y_pct_top'] < 20:
        mark = " ⚠️ 图 caption 太靠上（图可能在上一页）"
    
    print(f"第 {r['page']:3d}页 [{r['type']}] Y={r['y_pct_top']:5.1f}%-{r['y_pct_bot']:5.1f}%  {r['caption']}{mark}")

# 更严格的相邻页检查
print("\n=== 跨页检查：图 caption 在本页顶部，检查上一页是否有图内容 ===")
for i in range(len(results)):
    r = results[i]
    if r['type'] != 'FIG':
        continue
    # 图 caption 在页面前 25%
    if r['y_pct_top'] < 25:
        # 上一页末尾是否有大量 figure 残留
        prev_page = pdf.pages[r['page'] - 2] if r['page'] >= 2 else None
        if prev_page:
            prev_h = prev_page.height
            prev_words = prev_page.extract_words() or []
            # 上一页最后几个词的 Y 坐标
            if prev_words:
                last_y = max(w['top'] for w in prev_words)
                if last_y / prev_h > 0.90:
                    print(f"  第 {r['page']} 页 图 caption 在顶部 Y={r['y_pct_top']:.0f}%, 上一页内容延伸到 Y={last_y/prev_h*100:.0f}% 可能跨页: {r['caption']}")

print("\n=== 跨页检查：表格 caption 在本页顶部，通常正常（表在上页底部） ===")
for r in results:
    if r['type'] == 'TAB' and r['y_pct_top'] < 25:
        print(f"  第 {r['page']} 页 表 caption 在顶部 Y={r['y_pct_top']:.0f}%: {r['caption']}")

pdf.close()
print("\n检查完毕。")
