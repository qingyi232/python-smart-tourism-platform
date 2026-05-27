# -*- coding: utf-8 -*-
"""验证修改后的论文：结构、图编号、参考文献编号、引用插入情况。"""
import re
from docx import Document

DOC = r"F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(3).docx"
OUT = r"F:\26毕设2\基于Python的智能旅游服务平台\_thesis_verify.txt"


def has_image(p):
    return 'w:drawing' in p._p.xml or 'pic:pic' in p._p.xml


def main():
    doc = Document(DOC)
    lines = []

    # 1) 章节结构
    lines.append("=== HEADINGS & SUBSECTIONS ===")
    pattern_heading = re.compile(r'^\s*[\d]+(\.[\d]+){0,2}\s*\S')
    for i, p in enumerate(doc.paragraphs):
        t = (p.text or '').strip()
        if not t:
            continue
        if pattern_heading.match(t) and len(t) < 80 and ('章' in t or '.' in t.split()[0] or t.split('.')[0].isdigit()):
            style = p.style.name if p.style else ''
            lines.append(f"  #{i:>4} [{style[:12]}] {t}")

    # 2) 图列表（按出现顺序）
    lines.append("\n=== FIGURES ===")
    fig_idx = 0
    for i, p in enumerate(doc.paragraphs):
        if has_image(p):
            for j in range(i, min(i + 4, len(doc.paragraphs))):
                cap = (doc.paragraphs[j].text or '').strip()
                if cap.startswith('图') and ('-' in cap[:6] or '为' in cap[:6]):
                    fig_idx += 1
                    lines.append(f"  IMG#{i:>4} cap#{j:>4} : {cap[:60]}")
                    break

    # 3) 参考文献编号
    lines.append("\n=== REFERENCES (numbered?) ===")
    in_ref = False
    for i, p in enumerate(doc.paragraphs):
        t = (p.text or '').strip()
        if t.startswith('参考文献'):
            in_ref = True
            continue
        if in_ref:
            if t.startswith('致'):
                break
            if t:
                lines.append(f"  #{i:>4} {t[:130]}")

    # 4) 正文中所有"[X]"引用出现
    lines.append("\n=== BODY CITATIONS [N] OCCURRENCES ===")
    cite_pat = re.compile(r'\[(\d+)\]')
    for i, p in enumerate(doc.paragraphs):
        t = p.text or ''
        cites = cite_pat.findall(t)
        if cites:
            cite_str = ','.join(cites)
            lines.append(f"  #{i:>4} [{cite_str}] {t[:120]}")

    # 5) 检查正文是否还有遗留"图5-3/5-4/5-6"引用
    lines.append("\n=== LINGERING 5-3/5-4/5-6 REFS ===")
    for i, p in enumerate(doc.paragraphs):
        t = p.text or ''
        if any(s in t for s in ['图5-3', '图5-4', '图5-6']):
            if '图5-3 首页' in t or '图5-4 景点列表' in t or '图5-6 酒店列表' in t:
                continue
            lines.append(f"  #{i:>4} {t[:150]}")

    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f"OK -> {OUT}")


if __name__ == '__main__':
    main()
