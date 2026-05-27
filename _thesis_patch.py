# -*- coding: utf-8 -*-
"""对修改后文档做最终补丁：
1) 修复景点列表段 "如图5-7所示" → "如图5-4所示"
2) 把段尾 [8] 移到 "RESTful API设计风格" 之后
"""
from docx import Document
DOC = r"F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(3).docx"


def get_full_text(p):
    return ''.join(r.text or '' for r in p.runs)


def patch_text(p, old, new):
    if not p.runs:
        return False
    for r in p.runs:
        if old in (r.text or ''):
            r.text = r.text.replace(old, new)
            return True
    full = get_full_text(p)
    if old in full:
        new_full = full.replace(old, new)
        p.runs[0].text = new_full
        for r in p.runs[1:]:
            r.text = ''
        return True
    return False


def main():
    doc = Document(DOC)
    n = 0

    for p in doc.paragraphs:
        t = p.text or ''
        if '景点列表界面是平台核心资源展示页面' in t and '如图5-7所示' in t:
            patch_text(p, '如图5-7所示', '如图5-4所示')
            n += 1
            break

    for p in doc.paragraphs:
        t = p.text or ''
        if 'RESTful API设计风格' in t and '所有接口返回JSON格式数据' in t and '核心API接口[8]' in t:
            full = get_full_text(p)
            full = full.replace('核心API接口[8]', '核心API接口')
            full = full.replace('系统采用RESTful API设计风格', '系统采用RESTful API设计风格[8]')
            p.runs[0].text = full
            for r in p.runs[1:]:
                r.text = ''
            n += 1
            break

    doc.save(DOC)
    print(f"[OK] patched {n} fixes")


if __name__ == '__main__':
    main()
