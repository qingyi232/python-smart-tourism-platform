# -*- coding: utf-8 -*-
"""扫描修改后文档中所有"图X-X"引用，标出不合理或遗漏的位置。"""
import re
from docx import Document

DOC = r"F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(3).docx"
OUT = r"F:\26毕设2\基于Python的智能旅游服务平台\_thesis_scan_after.txt"
PAT_FIG = re.compile(r'图\s*(\d+)\s*[-—‐]\s*(\d+)')


def main():
    doc = Document(DOC)
    lines = []
    for i, p in enumerate(doc.paragraphs):
        text = p.text or ''
        figs = PAT_FIG.findall(text)
        if figs:
            tags = ','.join(f'{a}-{b}' for a, b in figs)
            lines.append(f"#{i:>4} [FIG {tags}] {text[:200]}")
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f"OK -> {OUT} ({len(lines)} hits)")


if __name__ == '__main__':
    main()
