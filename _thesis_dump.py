# -*- coding: utf-8 -*-
"""把论文结构以 UTF-8 输出到 _thesis_dump.txt 方便核对中文。"""
import os
from docx import Document

DOCX = r"F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(2).docx"
OUT = r"F:\26毕设2\基于Python的智能旅游服务平台\_thesis_dump.txt"


def para_has_image(p) -> bool:
    xml = p._p.xml
    return ('w:drawing' in xml) or ('pic:pic' in xml) or ('w:object' in xml)


def main():
    doc = Document(DOCX)
    lines = []
    lines.append(f"total_paragraphs={len(doc.paragraphs)}")
    lines.append("")
    for i, p in enumerate(doc.paragraphs):
        text = p.text or ''
        style = p.style.name if p.style else ''
        marker = '[IMG]' if para_has_image(p) else ('     ')
        lines.append(f"{i:>4} {marker} <{style[:10]:<10}> {text[:180]}")

    # tables
    lines.append("\n\n========== TABLES ==========")
    for ti, t in enumerate(doc.tables):
        lines.append(f"\n-- Table#{ti} rows={len(t.rows)} cols={len(t.columns)}")
        for ri, row in enumerate(t.rows[:20]):
            cells = [c.text.replace('\n', ' ')[:60] for c in row.cells]
            lines.append(f"   R{ri}: {' | '.join(cells)}")
        if len(t.rows) > 20:
            lines.append(f"   ... ({len(t.rows) - 20} more rows)")

    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f"OK -> {OUT} ({len(lines)} lines)")


if __name__ == '__main__':
    main()
