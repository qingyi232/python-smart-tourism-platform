import sys; sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
doc = Document(r'F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(2).docx')
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
for i in [221,222,223,224,225,226,227]:
    p = doc.paragraphs[i]
    text = p.text.strip()
    drawings = p._element.findall('.//w:drawing', ns)
    img = ' [IMG]' if drawings else ''
    print(f'[{i}]{img} "{text[:80]}"')

print()
# Check formatting of existing subsection headings (4.3.1, 4.3.2) for reference
for i in [178, 183, 189]:
    p = doc.paragraphs[i]
    text = p.text.strip()
    runs = p.runs
    if runs:
        r = runs[0]
        font = r.font
        print(f'[{i}] "{text}" | bold={font.bold} size={font.size} name={font.name}')
    ppr = p._element.find('.//w:pPr', ns)
    if ppr is not None:
        from lxml import etree
        print(f'  pPr XML: {etree.tostring(ppr, encoding="unicode")[:200]}')
