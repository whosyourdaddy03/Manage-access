import pdfplumber
pdf = pdfplumber.open(r'D:\Graduate\a20261212\main.pdf')
page = pdf.pages[4]
text = page.extract_text() or ''
for line in text.split('\n'):
    print(repr(line))
pdf.close()
