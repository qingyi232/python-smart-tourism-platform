# -*- coding: utf-8 -*-
"""检查关键段落的格式（字体、style、对齐方式等），确认保持原格式。"""
from docx import Document
DOC = r"F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(3).docx"
OUT = r"F:\26毕设2\基于Python的智能旅游服务平台\_thesis_format_check.txt"


def runs_info(p):
    out = []
    for r in p.runs:
        info = {
            'text_preview': (r.text or '')[:30],
            'bold': r.bold,
            'italic': r.italic,
            'font_name': r.font.name,
            'font_size_pt': (r.font.size.pt if r.font.size else None),
            'color': str(r.font.color.rgb) if r.font.color and r.font.color.rgb else None,
        }
        out.append(info)
    return out


def main():
    doc = Document(DOC)
    KEYS = [
        ('4.3.1 概念结构设计', 'template heading'),
        ('5.2.1 用户注册与登录', 'new subsection'),
        ('5.2.2 景点浏览、收藏与预订', 'new subsection'),
        ('5.2.3 游记社区与智能推荐', 'new subsection'),
        ('5.2.4 用户主要界面展示', 'new subsection'),
        ('5.2.5 智能推荐与个人中心界面', 'new subsection'),
        ('5.3.1 管理后台总览与仪表盘', 'new subsection'),
        ('5.3.5 数据统计与可视化', 'new subsection'),
        ('图4-2 系统功能模块图', 'fig caption'),
        ('图4-3 用户登录流程图', 'moved fig caption'),
        ('图4-4 景点/酒店预订流程图', 'moved fig caption'),
        ('图4-5 智能推荐算法流程图', 'moved fig caption'),
        ('图4-6 系统E-R实体关系图', 'renumbered fig caption'),
        ('图5-1 登录界面图', 'unchanged fig'),
        ('图5-4 景点列表界面', 'renumbered fig'),
        ('图5-19 数据统计界面', 'renumbered fig'),
    ]
    lines = []
    for keyword, kind in KEYS:
        for i, p in enumerate(doc.paragraphs):
            if (p.text or '').strip() == keyword.strip():
                lines.append(f"=== {kind}: #{i} '{p.text}' style={p.style.name} align={p.alignment} ===")
                for ri, info in enumerate(runs_info(p)):
                    lines.append(f"  run#{ri}: {info}")
                lines.append('')
                break
        else:
            lines.append(f"!!! NOT FOUND: {keyword}")
            lines.append('')

    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    print(f"OK -> {OUT}")


if __name__ == '__main__':
    main()
