import sys
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document

doc = Document(r'F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(2).docx')

# Check between 4.4 and Chapter 5
print("=== Paragraphs 189-197 ===")
for i in range(189, 198):
    p = doc.paragraphs[i]
    text = p.text.strip()
    style = p.style.name if p.style else 'None'
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    drawings = p._element.findall('.//w:drawing', ns)
    img_info = ' [IMG]' if drawings else ''
    print(f'[{i}] [{style}]{img_info} "{text[:100]}"')

# Also check tables
print()
print("=== Tables ===")
for i, t in enumerate(doc.tables):
    if t.rows and t.rows[0].cells:
        first_cell = t.rows[0].cells[0].text.strip()[:50]
        print(f'Table {i}: rows={len(t.rows)}, cols={len(t.columns)}, first_cell="{first_cell}"')

# Check what's between table 4-5 and chapter 5
print()
print("=== All body elements between para 191 and 197 ===")
body = doc.element.body
found_191 = False
for elem in body:
    tag = elem.tag.split('}')[-1] if '}' in elem.tag else elem.tag
    if tag == 'p':
        # Find paragraph index
        for idx, p in enumerate(doc.paragraphs):
            if p._element is elem:
                if 191 <= idx <= 197:
                    text = p.text.strip()[:80]
                    print(f'  para[{idx}] "{text}"')
                break
    elif tag == 'tbl':
        print(f'  TABLE (rows={len(elem.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}tr"))})')
