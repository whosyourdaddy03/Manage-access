import pdfplumber
pdf = pdfplumber.open(r'D:\Graduate\a20261212\test_wide.pdf')
page = pdf.pages[0]
text = page.extract_text() or ''
print('TEXT:', repr(text))
for c in page.chars:
    print(f"  '{c['text']}' x={c['x0']:.0f}")
pdf.close()
