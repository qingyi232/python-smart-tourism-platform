# -*- coding: utf-8 -*-
"""读取新文档指定段。"""
from docx import Document
DOC = r"F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(3).docx"
TARGETS = [196, 215, 218, 224, 225, 238, 297, 225, 223, 226, 230, 231, 232, 233, 234, 235, 236, 237, 238, 239, 240, 248, 249, 250]
OUT = r"F:\26毕设2\基于Python的智能旅游服务平台\_thesis_paras_check.txt"

def main():
    doc = Document(DOC)
    lines = []
    for i in sorted(set(TARGETS)):
        if i >= len(doc.paragraphs):
            continue
        p = doc.paragraphs[i]
        full = ''.join(r.text or '' for r in p.runs)
        lines.append(f"=== #{i} ({len(p.runs)} runs) ===")
        lines.append(full)
        lines.append('')
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f"OK -> {OUT}")

if __name__ == '__main__':
    main()
