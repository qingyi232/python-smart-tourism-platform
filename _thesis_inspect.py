# -*- coding: utf-8 -*-
"""
论文结构侦察脚本：
1) 列出所有标题（heading 段落）与正文段落总数
2) 找出参考文献段落范围
3) 找出 5.2 / 5.3 当前的子节细分情况
4) 找出所有图片/流程图所在段落
"""
import os
import sys
from docx import Document
from docx.oxml.ns import qn

DOCX = r"F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(2).docx"


def is_heading_like(text: str) -> bool:
    t = text.strip()
    if not t:
        return False
    # 以章节号开头：1 / 1.1 / 1.1.1 / 第X章
    if t[:1].isdigit():
        head = t.split()[0].split(' ')[0]
        if all(ch.isdigit() or ch == '.' for ch in head) and len(head) <= 8:
            return True
    if t.startswith('第') and ('章' in t[:6]):
        return True
    if t in ('摘要', 'Abstract', '目录', '参考文献', '致谢', '附录'):
        return True
    return False


def para_has_image(p) -> bool:
    # 检查段落 XML 中是否含图片元素
    xml = p._p.xml
    return ('w:drawing' in xml) or ('pic:pic' in xml) or ('w:object' in xml)


def main():
    if not os.path.exists(DOCX):
        print(f"[ERR] not found: {DOCX}", file=sys.stderr)
        sys.exit(2)

    doc = Document(DOCX)
    total = len(doc.paragraphs)
    print(f"[INFO] total paragraphs: {total}")

    # 1) 所有标题/章节段
    print("\n=== HEADINGS ===")
    headings = []
    for i, p in enumerate(doc.paragraphs):
        text = (p.text or '').strip()
        style = p.style.name if p.style else ''
        if style.startswith('Heading') or is_heading_like(text):
            headings.append((i, style, text[:80]))
    for idx, st, tx in headings:
        print(f"  #{idx:>4}  [{st:14}] {tx}")

    # 2) 参考文献定位
    print("\n=== REFERENCES BLOCK ===")
    ref_start = None
    ref_end = None
    for i, p in enumerate(doc.paragraphs):
        t = (p.text or '').strip()
        if t.startswith('参考文献') and ref_start is None:
            ref_start = i
        elif ref_start is not None and (t.startswith('致谢') or t.startswith('附录')):
            ref_end = i
            break
    if ref_end is None:
        ref_end = total
    print(f"  ref_start={ref_start}, ref_end={ref_end}")
    if ref_start is not None:
        for i in range(ref_start, min(ref_end, ref_start + 60)):
            t = (doc.paragraphs[i].text or '').strip()
            if t:
                print(f"  #{i:>4} {t[:120]}")

    # 3) 5.2 / 5.3 子节当前状况
    print("\n=== SECTION 5.x DETAIL ===")
    in_section = None
    for i, p in enumerate(doc.paragraphs):
        t = (p.text or '').strip()
        if not t:
            continue
        if t.startswith('5.') or t.startswith('5 '):
            head = t.split()[0].split('.')
            if t.startswith('5.') and len(head) >= 2:
                print(f"  #{i:>4} [{p.style.name}] {t[:100]}")
        if t.startswith('6 ') or t.startswith('第6章') or t.startswith('6.'):
            print(f"  -- reached chap6 at #{i}")
            break

    # 4) 图片所在段落
    print("\n=== IMAGE PARAGRAPHS ===")
    imgs = []
    for i, p in enumerate(doc.paragraphs):
        if para_has_image(p):
            imgs.append(i)
    print(f"  total image paragraphs: {len(imgs)}")
    # 找最近的标题作为图片所属章节
    def nearest_heading_for(idx):
        for j in range(idx, -1, -1):
            t = (doc.paragraphs[j].text or '').strip()
            s = doc.paragraphs[j].style.name if doc.paragraphs[j].style else ''
            if s.startswith('Heading') or is_heading_like(t):
                return j, t[:60]
        return -1, ''
    for i in imgs:
        # 读取段落紧邻的图注：往下找最近含 "图" 字样的段
        cap = ''
        for j in range(i, min(i + 4, total)):
            t = (doc.paragraphs[j].text or '').strip()
            if t.startswith('图') and len(t) < 80:
                cap = t
                break
        hi, ht = nearest_heading_for(i)
        print(f"  img#para{i:>4}  cap={cap!r:30}  near_heading=#{hi} {ht!r}")

    print("\n=== DONE ===")


if __name__ == '__main__':
    main()
