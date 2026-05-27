# -*- coding: utf-8 -*-
"""扫描正文中所有「图X-X」「表X-X」引用，输出 UTF-8 文件。"""
import re
from docx import Document

DOCX = r"F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(2).docx"
OUT = r"F:\26毕设2\基于Python的智能旅游服务平台\_thesis_refs.txt"

PAT_FIG = re.compile(r'图\s*(\d+)\s*[-—‐]\s*(\d+)')
PAT_TAB = re.compile(r'表\s*(\d+)\s*[-—‐]\s*(\d+)')


def main():
    doc = Document(DOCX)
    lines = []
    for i, p in enumerate(doc.paragraphs):
        text = p.text or ''
        figs = PAT_FIG.findall(text)
        tabs = PAT_TAB.findall(text)
        if figs or tabs:
            tag = []
            if figs:
                tag.append('FIG ' + ','.join(f'{a}-{b}' for a, b in figs))
            if tabs:
                tag.append('TAB ' + ','.join(f'{a}-{b}' for a, b in tabs))
            lines.append(f"#{i:>4} [{'; '.join(tag)}] {text[:200]}")
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f"OK -> {OUT} ({len(lines)} hits)")


if __name__ == '__main__':
    main()
