# -*- coding: utf-8 -*-
"""读取指定段落完整内容（含跨run）。"""
from docx import Document
DOCX = r"F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(2).docx"
OUT = r"F:\26毕设2\基于Python的智能旅游服务平台\_thesis_full_paras.txt"
TARGETS = [126, 127, 128, 132, 133, 134, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149,
           152, 153, 154, 155, 156,
           179, 181, 190,
           203, 211, 213, 217, 219, 227, 231, 234, 237, 241, 244, 247, 250, 253,
           257, 258, 259, 262, 267, 272, 277, 282, 287,
           101, 102, 103, 105, 106, 107]
def main():
    doc = Document(DOCX)
    lines = []
    for i in sorted(set(TARGETS)):
        if i >= len(doc.paragraphs):
            continue
        p = doc.paragraphs[i]
        full = ''.join(r.text for r in p.runs)
        lines.append(f"=== #{i} ({len(p.runs)} runs) ===")
        lines.append(full)
        lines.append('')
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f"OK -> {OUT}")
if __name__ == '__main__':
    main()
