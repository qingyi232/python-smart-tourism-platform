# -*- coding: utf-8 -*-
"""
按答辩老师反馈对论文进行修改，保留原格式。

修改点：
1) 流程图迁移：图5-3/5-4/5-6 从第5章移到第4章（插入到 4.2 末尾，即图4-2 之后）
2) 第4章重编号：原 4-3 E-R 改为 4-6；新增 4-3/4-4/4-5（流程图）
3) 第5章重编号：图5-5/5-7..5-22 → 图5-3/5-4..5-19
4) 5.2/5.3 拆子节（插入三级标题，三级标题样式参照 4.3.1 风格）
5) 参考文献列表加 [1]..[15] 编号
6) 正文按领域插入引用标号 [1]..[15]
7) 同步修改正文中所有"如图X-X所示"引用
"""
import copy
import os
import shutil
import sys
from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt

SRC = r"F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(2).docx"
DST = r"F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(3).docx"
BACKUP = r"F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(2)_backup.docx"


# ==================== 工具函数 ====================

def get_full_text(p):
    return ''.join(r.text or '' for r in p.runs)


def replace_text_in_paragraph(p, old, new):
    """替换段落文本，尽量保留原格式。优先单 run 内替换；跨 run 时合并到首 run。"""
    if not p.runs:
        return False
    for r in p.runs:
        if old in (r.text or ''):
            r.text = r.text.replace(old, new)
            return True
    full = ''.join((r.text or '') for r in p.runs)
    if old in full:
        new_full = full.replace(old, new)
        p.runs[0].text = new_full
        for r in p.runs[1:]:
            r.text = ''
        return True
    return False


def append_text_to_paragraph(p, suffix):
    """在段尾追加文本，沿用最后一个 run 的格式。"""
    if not p.runs:
        p.add_run(suffix)
        return
    last = p.runs[-1]
    last.text = (last.text or '') + suffix


def insert_text_before_period(p, marker_old_tail, citation):
    """在段尾句号前插入引用标号。例：marker_old_tail="。" → "...内容[X]。"
    若找不到末尾句号，则直接 append。
    """
    full = get_full_text(p)
    if full.endswith(marker_old_tail):
        new_text = full[: -len(marker_old_tail)] + citation + marker_old_tail
        p.runs[0].text = new_text
        for r in p.runs[1:]:
            r.text = ''
        return True
    append_text_to_paragraph(p, citation)
    return False


def insert_para_before(doc, anchor_para, text, style_name='Normal', heading_template_para=None):
    """在 anchor 段之前插入一个新段。可选样式名 / 模板段（复制其格式）。"""
    new_p_xml = copy.deepcopy((heading_template_para or anchor_para)._element)
    new_p = anchor_para._element.addprevious(new_p_xml)

    from docx.text.paragraph import Paragraph
    np = Paragraph(new_p_xml, anchor_para._parent)
    runs = list(np.runs)
    if runs:
        runs[0].text = text
        for r in runs[1:]:
            r.text = ''
    else:
        np.add_run(text)
    if style_name and style_name != (heading_template_para.style.name if heading_template_para else ''):
        try:
            np.style = doc.styles[style_name]
        except KeyError:
            pass
    return np


def find_para_index(doc, predicate):
    for i, p in enumerate(doc.paragraphs):
        if predicate(p):
            return i
    return -1


def move_block_after(blocks, anchor_element):
    """将一组段元素整体移动到 anchor 之后（按 blocks 顺序保留）。"""
    cur = anchor_element
    for ele in blocks:
        ele.getparent().remove(ele)
        cur.addnext(ele)
        cur = ele


# ==================== 主流程 ====================

def main():
    if not os.path.exists(SRC):
        print(f"[ERR] source not found: {SRC}")
        sys.exit(2)

    if not os.path.exists(BACKUP):
        shutil.copy(SRC, BACKUP)
        print(f"[OK] backup -> {BACKUP}")

    doc = Document(SRC)
    paras = doc.paragraphs
    total = len(paras)
    print(f"[INFO] total paragraphs: {total}")

    # ========== Step 1：定位关键段（按文本特征锚定，避免硬编码索引偏移）==========

    def idx_of(start, exact_text):
        for i in range(start, total):
            t = (paras[i].text or '').strip()
            if t == exact_text:
                return i
        return -1

    def idx_of_contains(start, sub):
        for i in range(start, total):
            t = paras[i].text or ''
            if sub in t:
                return i
        return -1

    def has_image(p):
        return 'w:drawing' in p._p.xml or 'pic:pic' in p._p.xml

    idx_fig_4_2_cap = idx_of_contains(0, '图4-2 系统功能模块图')
    idx_fig_4_3_old_cap = idx_of_contains(0, '图4-3 系统E-R实体关系图')
    idx_5_2 = idx_of(0, '5.2 用户端功能实现')
    idx_5_3 = idx_of(0, '5.3 管理端功能实现')
    idx_chap6 = idx_of(0, '6 系统测试')
    idx_refs_header = idx_of(0, '参考文献')

    print(f"[LOC] fig4-2 cap={idx_fig_4_2_cap}, fig4-3 cap={idx_fig_4_3_old_cap}")
    print(f"[LOC] 5.2={idx_5_2}, 5.3={idx_5_3}, chap6={idx_chap6}, refs={idx_refs_header}")

    if min(idx_fig_4_2_cap, idx_fig_4_3_old_cap, idx_5_2, idx_5_3, idx_chap6, idx_refs_header) < 0:
        print("[ERR] cannot locate one or more anchor paragraphs.")
        sys.exit(3)

    # 找到 5-3 / 5-4 / 5-6 图片段（IMG）+ 图注段 element
    def find_image_block(caption_text):
        """根据图注定位图片段+图注段。图片段紧邻图注段之前。"""
        cap_idx = idx_of_contains(idx_5_2, caption_text)
        if cap_idx < 0:
            return None, None
        for j in range(cap_idx - 1, max(idx_5_2, cap_idx - 5), -1):
            if has_image(paras[j]):
                return paras[j]._element, paras[cap_idx]._element
        return None, paras[cap_idx]._element

    img5_3, cap5_3 = find_image_block('图5-3 用户登录流程图')
    img5_4, cap5_4 = find_image_block('图5-4 景点/酒店预订流程图')
    img5_6, cap5_6 = find_image_block('图5-6 智能推荐算法流程图')

    if not all([img5_3, cap5_3, img5_4, cap5_4, img5_6, cap5_6]):
        print("[ERR] flowchart image blocks not all found.")
        print(f"  5-3 img={img5_3 is not None}, cap={cap5_3 is not None}")
        print(f"  5-4 img={img5_4 is not None}, cap={cap5_4 is not None}")
        print(f"  5-6 img={img5_6 is not None}, cap={cap5_6 is not None}")
        sys.exit(4)

    # ========== Step 2：把 5-3 / 5-4 / 5-6 移到 图4-2 图注之后 ==========
    anchor_4_2 = paras[idx_fig_4_2_cap]._element
    blocks_in_order = [img5_3, cap5_3, img5_4, cap5_4, img5_6, cap5_6]
    move_block_after(blocks_in_order, anchor_4_2)
    print("[OK] moved 5-3/5-4/5-6 to chapter 4")

    # 移动完后，doc.paragraphs 顺序变了。重新获取。
    doc_paras = doc.paragraphs

    # ========== Step 3：改图注文本 ==========
    # 已迁过去的 3 张流程图的图注：原 5-3/5-4/5-6 → 4-3/4-4/4-5
    cap_renames = [
        ('图5-3 用户登录流程图', '图4-3 用户登录流程图'),
        ('图5-4 景点/酒店预订流程图', '图4-4 景点/酒店预订流程图'),
        ('图5-6 智能推荐算法流程图', '图4-5 智能推荐算法流程图'),
        ('图4-3 系统E-R实体关系图', '图4-6 系统E-R实体关系图'),
        ('图5-5 首页图', '图5-3 首页图'),
        ('图5-7 景点列表界面', '图5-4 景点列表界面'),
        ('图5-8 景点详情界面', '图5-5 景点详情界面'),
        ('图5-9 酒店列表界面', '图5-6 酒店列表界面'),
        ('图5-10 美食列表界面', '图5-7 美食列表界面'),
        ('图5-11 游记社区列表界面', '图5-8 游记社区列表界面'),
        ('图5-12 智能推荐界面', '图5-9 智能推荐界面'),
        ('图5-13 我的收藏界面', '图5-10 我的收藏界面'),
        ('图5-14 我的订单界面', '图5-11 我的订单界面'),
        ('图5-15 行程规划界面', '图5-12 行程规划界面'),
        ('图5-16为管理员界面图', '图5-13 管理员界面图'),
        ('图5-17 管理后台仪表盘界面', '图5-14 管理后台仪表盘界面'),
        ('图5-18 景点管理界面', '图5-15 景点管理界面'),
        ('图5-19 用户管理界面', '图5-16 用户管理界面'),
        ('图5-20 订单管理界面', '图5-17 订单管理界面'),
        ('图5-21 游记审核管理界面', '图5-18 游记审核管理界面'),
        ('图5-22 数据统计界面', '图5-19 数据统计界面'),
    ]

    rename_count = 0
    for p in doc.paragraphs:
        for old, new in cap_renames:
            if replace_text_in_paragraph(p, old, new):
                rename_count += 1
                break
    print(f"[OK] renamed {rename_count} captions/refs")

    # ========== Step 4：改正文中所有"如图X-X所示"、"图X-X展示了"引用 ==========
    body_renames = [
        ('图4-3展示了E-R实体关系图', '图4-6展示了E-R实体关系图'),
        ('图5-1和5-2为登录注册页面，图5-3展示了登录流程图', '图5-1和5-2为登录注册页面，图4-3展示了登录流程图'),
        ('图5-4展示了预订流程', '图4-4展示了预订流程'),
        ('图5-5为首页图，图5-6展示了推荐算法的流程', '图5-3为首页图，图4-5展示了推荐算法的流程'),
        ('如图5-8所示', '如图5-5所示'),
        ('如图5-9所示', '如图5-6所示'),
        ('如图5-10所示', '如图5-7所示'),
        ('如图5-11所示', '如图5-8所示'),
        ('如图5-12所示', '如图5-9所示'),
        ('如图5-13所示', '如图5-10所示'),
        ('如图5-14所示', '如图5-11所示'),
        ('如图5-15所示', '如图5-12所示'),
        ('图5-16为管理员界面图', '图5-13为管理员界面图'),
        ('如图5-17所示', '如图5-14所示'),
        ('如图5-18所示', '如图5-15所示'),
        ('如图5-19所示', '如图5-16所示'),
        ('如图5-20所示', '如图5-17所示'),
        ('如图5-21所示', '如图5-18所示'),
        ('如图5-22所示', '如图5-19所示'),
    ]

    body_count = 0
    for p in doc.paragraphs:
        for old, new in body_renames:
            if replace_text_in_paragraph(p, old, new):
                body_count += 1
    print(f"[OK] updated {body_count} body refs")

    # ========== Step 5：插入子节标题（5.2.1 ~ 5.2.5 / 5.3.1 ~ 5.3.5）==========
    # 模板段：使用 4.3.1 "概念结构设计" 段（三级标题样式）
    idx_4_3_1 = find_para_index(doc, lambda p: (p.text or '').strip() == '4.3.1 概念结构设计')
    if idx_4_3_1 < 0:
        print("[WARN] template heading 4.3.1 not found, fallback to Normal style")
        template_heading = None
    else:
        template_heading = doc.paragraphs[idx_4_3_1]

    # 5.2 子节插入点（按内容主题，文本锚定）
    subsections_5_2 = [
        ('5.2.1 用户注册与登录', '用户注册与登录功能由独立的全屏页面实现'),
        ('5.2.2 景点浏览、收藏与预订', '景点浏览功能是平台的核心'),
        ('5.2.3 游记社区与智能推荐', '游记社区功能允许用户发布旅行心得'),
        ('5.2.4 用户主要界面展示', '用户注册界面是智能旅游服务平台面向新用户'),
        ('5.2.5 智能推荐与个人中心界面', '智能推荐界面是平台个性化服务能力的集中体现'),
    ]
    subsections_5_3 = [
        ('5.3.1 管理后台总览与仪表盘', '管理后台采用独立的页面布局'),
        ('5.3.2 景点资源管理', '景点管理界面提供景点信息完整的增删改查管理功能'),
        ('5.3.3 用户账号管理', '用户管理界面用于管理员对平台全部注册用户进行统一管理'),
        ('5.3.4 订单管理与游记审核', '订单管理界面集中展示平台所有用户的预订订单数据'),
        ('5.3.5 数据统计与可视化', '数据统计界面为管理员提供多维度、可视化、深层次的平台运营数据分析'),
    ]

    def insert_subsections(plan):
        nonlocal_count = 0
        for title, anchor_text in plan:
            anchor_idx = find_para_index(doc, lambda p, t=anchor_text: t in (p.text or ''))
            if anchor_idx < 0:
                print(f"  [WARN] cannot find anchor: {anchor_text[:30]}")
                continue
            anchor_para = doc.paragraphs[anchor_idx]
            insert_para_before(doc, anchor_para, title,
                               style_name=(template_heading.style.name if template_heading else 'Normal'),
                               heading_template_para=template_heading)
            nonlocal_count += 1
        return nonlocal_count

    n_5_2 = insert_subsections(subsections_5_2)
    print(f"[OK] inserted {n_5_2}/5 subsections for 5.2")

    n_5_3 = insert_subsections(subsections_5_3)
    print(f"[OK] inserted {n_5_3}/5 subsections for 5.3")

    # ========== Step 6：参考文献列表加 [1]..[15] 编号 ==========
    refs_targets = [
        '董付国.Python程序设计基础',
        'Matthes E.Python Crash Course',
        '黄勇.Flask Web全栈开发实战',
        'Aggarwal S.Flask Framework Cookbook',
        '黑马程序员. MySQL数据库原理',
        'Grippa V,Kuzmichev S. Learning MySQL',
        '黑马程序员.Bootstrap响应式',
        'Amundsen M.RESTful Web API Patterns',
        '肖睿,董峰.Python数据分析',
        '彭鑫,游依勇,赵文耘.现代软件工程',
        '范路桥,高洁,段班祥.基于Python+Flask+ECharts',
        'Yoon J, Choi C. Real-Time Context-Aware Recommendation',
        '林芷航.融合云技术与关联分析算法',
        '曾琪洁,张淑萍.基于改进CNN的智慧旅游',
        '崔释文,孙晨瑜,王国昌',
    ]

    ref_count = 0
    for i, key in enumerate(refs_targets, start=1):
        for p in doc.paragraphs:
            full = get_full_text(p)
            if key in full and not full.lstrip().startswith(f'[{i}]'):
                stripped = full.lstrip()
                lead_ws = full[: len(full) - len(stripped)]
                new_full = lead_ws + f'[{i}] ' + stripped
                if p.runs:
                    p.runs[0].text = new_full
                    for r in p.runs[1:]:
                        r.text = ''
                ref_count += 1
                break
    print(f"[OK] numbered {ref_count}/15 references")

    # ========== Step 7：正文中插入引用标号 ==========
    citations = [
        ('Python已经成为当今世界上使用最为广泛的编程语言之一', '[1]'),
        ('既支持面向对象编程，也支持函数式编程', '[2]'),
        ('选择Python作为后端主要开发语言', '[1][2]'),
        ('Flask是一款基于Python的轻量级Web开发框架', '[3]'),
        ('Flask框架本身保持核心精简', '[4]'),
        ('选用Flask框架作为后端核心', '[3][4]'),
        ('MySQL是目前应用最为广泛的开源关系型数据库', '[5]'),
        ('本项目选用MySQL', '[5][6]'),
        ('SQLAlchemy是Python社区中应用最广泛的ORM框架', '[6]'),
        ('Bootstrap是由Twitter团队开发的一款开源前端CSS框架', '[7]'),
        ('景点列表采用栅格卡片式展示', '[7]'),
        ('基于内容的推荐算法（Content-Based Filtering）', '[14]'),
        ('系统筛选出与用户兴趣最匹配的景点进行推荐', '[14]'),
        ('项目具有良好的可行性', '[10]'),
        ('系统采用RESTful API设计风格', '[8]'),
        ('为其他游客的出行决策提供了有价值的参考信息', '[11]'),
        ('能够同时考虑景点吸引力、交通便利性和时间约束等多个因素', '[13]'),
        ('构建一个功能完整的旅游服务平台', '[15]'),
        ('大幅提升了用户的预订转化率', '[12]'),
        ('为运营策略调整、资源优化、推广活动提供科学、可靠的数据支持', '[9]'),
    ]

    cite_count = 0
    seen_paras = set()
    for keyword, citation in citations:
        for i, p in enumerate(doc.paragraphs):
            if i in seen_paras:
                continue
            full = get_full_text(p)
            if keyword in full:
                ends = ('。', '；', '：', '.', ';', ':')
                inserted = False
                for sep in ends:
                    pat = keyword + sep
                    if pat in full:
                        new_full = full.replace(pat, keyword + citation + sep, 1)
                        p.runs[0].text = new_full
                        for r in p.runs[1:]:
                            r.text = ''
                        inserted = True
                        break
                if not inserted:
                    if full.endswith('。') or full.endswith('.'):
                        new_full = full[:-1] + citation + full[-1]
                    else:
                        new_full = full + citation
                    p.runs[0].text = new_full
                    for r in p.runs[1:]:
                        r.text = ''
                seen_paras.add(i)
                cite_count += 1
                break
    print(f"[OK] inserted {cite_count}/{len(citations)} body citations")

    # ========== Step 8：保存 ==========
    doc.save(DST)
    print(f"\n[DONE] -> {DST}")


if __name__ == '__main__':
    main()
