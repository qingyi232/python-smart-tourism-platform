import sys; sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
from lxml import etree
doc = Document(r'F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(2).docx')
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

# Get full XML of heading paragraphs
for i in [170, 174, 178, 183, 189, 202, 256]:
    p = doc.paragraphs[i]
    text = p.text.strip()
    xml = etree.tostring(p._element, encoding='unicode', pretty_print=True)
    print(f'=== [{i}] "{text}" ===')
    print(xml[:600])
    print()

# Check 5.2 heading format
print("=== Section 5.2 heading ===")
p = doc.paragraphs[202]
runs = p.runs
for j, r in enumerate(runs):
    print(f'  run[{j}]: text="{r.text}" bold={r.font.bold} size={r.font.size} name={r.font.name}')
