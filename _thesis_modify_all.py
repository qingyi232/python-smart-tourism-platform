"""
论文三项修改脚本（v3 修正版）：
1. 流程图迁移到第4章（新增4.5节）
2. 5.2/5.3 拆分子节
3. 参考文献[1]~[15]插入正文
4. 图号重编号（单次正则替换，避免连锁）
"""
import sys, copy, re
sys.stdout.reconfigure(encoding='utf-8')
from docx import Document
from docx.oxml.ns import qn
from lxml import etree

SRC = r'F:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智慧旅游服务平台的设计与实现(2).docx'
DST = SRC.replace('(2).docx', '(3).docx')

doc = Document(SRC)
body = doc.element.body
WNS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'

def find_para_idx(text_prefix, skip_toc=True):
    for i, p in enumerate(doc.paragraphs):
        if skip_toc:
            style = p.style.name if p.style else ''
            if 'toc' in style.lower():
                continue
        if p.text.strip().startswith(text_prefix):
            return i
    return None

def get_para_element(idx):
    return doc.paragraphs[idx]._element

def make_heading_para(text, level='subsection'):
    ref_idx = 178 if level == 'subsection' else 170
    p_elem = copy.deepcopy(get_para_element(ref_idx))
    for r in p_elem.findall(qn('w:r')):
        p_elem.remove(r)
    r_elem = etree.SubElement(p_elem, qn('w:r'))
    rpr_src = get_para_element(ref_idx).find(qn('w:r'))
    if rpr_src is not None:
        rpr = rpr_src.find(qn('w:rPr'))
        if rpr is not None:
            r_elem.insert(0, copy.deepcopy(rpr))
    t_elem = etree.SubElement(r_elem, qn('w:t'))
    t_elem.text = text
    t_elem.set(qn('xml:space'), 'preserve')
    return p_elem

def make_body_para(text):
    ref_idx = 171
    p_elem = copy.deepcopy(get_para_element(ref_idx))
    for r in p_elem.findall(qn('w:r')):
        p_elem.remove(r)
    r_elem = etree.SubElement(p_elem, qn('w:r'))
    ref_run = get_para_element(ref_idx).find(qn('w:r'))
    if ref_run is not None:
        rpr = ref_run.find(qn('w:rPr'))
        if rpr is not None:
            r_elem.insert(0, copy.deepcopy(rpr))
    t_elem = etree.SubElement(r_elem, qn('w:t'))
    t_elem.text = text
    t_elem.set(qn('xml:space'), 'preserve')
    return p_elem

def find_refs_section_start():
    """Find the actual 参考文献 section heading (not the TOC entry)."""
    for i, p in enumerate(doc.paragraphs):
        text = p.text.strip()
        style = p.style.name if p.style else ''
        if text == '参考文献' and 'toc' not in style.lower():
            return i
    return None

def add_superscript_ref_by_text(search_text, ref_text, skip_refs_section=True):
    """Add superscript reference after the paragraph containing search_text."""
    refs_start = find_refs_section_start()
    for i, p in enumerate(doc.paragraphs):
        if skip_refs_section and refs_start is not None and i >= refs_start:
            continue
        if search_text in p.text:
            p_elem = p._element
            r_elem = etree.SubElement(p_elem, qn('w:r'))
            rpr = etree.SubElement(r_elem, qn('w:rPr'))
            vertAlign = etree.SubElement(rpr, qn('w:vertAlign'))
            vertAlign.set(qn('w:val'), 'superscript')
            sz = etree.SubElement(rpr, qn('w:sz'))
            sz.set(qn('w:val'), '21')
            szCs = etree.SubElement(rpr, qn('w:szCs'))
            szCs.set(qn('w:val'), '21')
            rFonts = etree.SubElement(rpr, qn('w:rFonts'))
            rFonts.set(qn('w:ascii'), 'Times New Roman')
            rFonts.set(qn('w:hAnsi'), 'Times New Roman')
            t_elem = etree.SubElement(r_elem, qn('w:t'))
            t_elem.text = ref_text
            t_elem.set(qn('xml:space'), 'preserve')
            return i, p.text.strip()[:50]
    return None, None

# Build figure number mapping (old ch5 number → new ch5 number)
# 原 5-1,5-2 不变; 5-3,5-4,5-6 移走; 剩余重编号
removed = {3, 4, 6}
old_nums = [n for n in range(1, 23) if n not in removed]
fig5_map = {}
for new_seq, old_num in enumerate(old_nums, start=1):
    if old_num != new_seq:
        fig5_map[old_num] = new_seq

def renumber_fig5_text(text):
    """Single-pass regex replacement for figure numbers."""
    def replacer(m):
        old_num = int(m.group(1))
        if old_num in fig5_map:
            return f'图5-{fig5_map[old_num]}'
        return m.group(0)
    return re.sub(r'图5-(\d+)', replacer, text)

print("=" * 60)
print("开始修改论文...")
print("=" * 60)

# ============================================================
# STEP 1: 流程图迁移到第4章
# ============================================================
print("\n[STEP 1] 迁移流程图到第4章...")

flowchart_captions = [
    '图5-3 用户登录流程图',
    '图5-4 景点/酒店预订流程图',
    '图5-6 智能推荐算法流程图',
]

flowchart_elements = []
for caption_text in flowchart_captions:
    cap_idx = find_para_idx(caption_text)
    if cap_idx is None:
        print(f"  WARNING: 未找到 '{caption_text}'")
        continue
    img_idx = cap_idx - 1
    img_elem = get_para_element(img_idx)
    cap_elem = get_para_element(cap_idx)
    ns = {'w': WNS}
    has_img = len(img_elem.findall('.//w:drawing', ns)) > 0
    if not has_img:
        print(f"  WARNING: [{img_idx}] 不含图片")
        continue
    flowchart_elements.append((copy.deepcopy(img_elem), copy.deepcopy(cap_elem), img_elem, cap_elem))
    print(f"  找到: [{img_idx}] IMG + [{cap_idx}] '{caption_text}'")

insert_point_idx = find_para_idx('5 系统实现')
insert_point = get_para_element(insert_point_idx)

empty_paras_before_ch5 = []
for i in range(insert_point_idx - 1, max(insert_point_idx - 6, 0), -1):
    if doc.paragraphs[i].text.strip() == '':
        empty_paras_before_ch5.append(get_para_element(i))
    else:
        break
for ep in empty_paras_before_ch5[1:]:
    body.remove(ep)

section_heading = make_heading_para('4.5 核心业务流程设计', level='section')
intro_text = make_body_para('为清晰展示系统核心业务的处理逻辑，本节给出用户登录、景点/酒店预订以及智能推荐算法三个关键流程的流程图设计。')

insert_point.addprevious(section_heading)
section_heading.addnext(intro_text)

new_captions = [
    '图4-4 用户登录流程图',
    '图4-5 景点/酒店预订流程图',
    '图4-6 智能推荐算法流程图',
]

last_inserted = intro_text
for i, (img_copy, cap_copy, _, _) in enumerate(flowchart_elements):
    last_inserted.addnext(img_copy)
    img_copy.addnext(cap_copy)
    for r in cap_copy.findall(qn('w:r')):
        for t in r.findall(qn('w:t')):
            t.text = new_captions[i]
    last_inserted = cap_copy

for _, _, orig_img, orig_cap in flowchart_elements:
    body.remove(orig_img)
    body.remove(orig_cap)

print(f"  已迁移 {len(flowchart_elements)} 个流程图到第4章")

# ============================================================
# STEP 2: 5.2 拆分子节
# ============================================================
print("\n[STEP 2] 拆分 5.2 为子节...")

subsections_52 = [
    ('5.2.1 用户注册与登录模块', '用户注册与登录功能由独立的全屏页面实现'),
    ('5.2.2 景点浏览与收藏预订模块', '景点浏览功能是平台的核心'),
    ('5.2.3 游记社区与订单模块', '游记社区功能允许用户发布旅行心得'),
    ('5.2.4 智能推荐模块', '智能推荐功能是平台的技术亮点'),
    ('5.2.5 用户端界面展示', '用户注册界面是智能旅游服务平台面向新用户'),
]

for heading_text, content_start in subsections_52:
    target_idx = find_para_idx(content_start)
    if target_idx is None:
        print(f"  WARNING: 未找到 '{content_start[:30]}...'")
        continue
    target_elem = get_para_element(target_idx)
    heading_elem = make_heading_para(heading_text, level='subsection')
    target_elem.addprevious(heading_elem)
    print(f"  插入: {heading_text}")

# ============================================================
# STEP 3: 5.3 拆分子节
# ============================================================
print("\n[STEP 3] 拆分 5.3 为子节...")

subsections_53 = [
    ('5.3.1 管理后台概览与仪表盘', '管理后台采用独立的页面布局'),
    ('5.3.2 景点管理模块', '景点管理界面提供景点信息完整的增删改查管理功能'),
    ('5.3.3 用户管理模块', '用户管理界面用于管理员对平台全部注册用户'),
    ('5.3.4 订单与游记管理模块', '订单管理界面集中展示平台所有用户的预订订单数据'),
    ('5.3.5 数据统计与可视化模块', '数据统计界面为管理员提供多维度'),
]

for heading_text, content_start in subsections_53:
    target_idx = find_para_idx(content_start)
    if target_idx is None:
        print(f"  WARNING: 未找到 '{content_start[:30]}...'")
        continue
    target_elem = get_para_element(target_idx)
    heading_elem = make_heading_para(heading_text, level='subsection')
    target_elem.addprevious(heading_elem)
    print(f"  插入: {heading_text}")

# ============================================================
# STEP 4: 图号重编号（单次正则替换）
# ============================================================
print("\n[STEP 4] 重编号第5章图号...")
print(f"  映射表: {fig5_map}")

rename_count = 0
for p in doc.paragraphs:
    text = p.text
    if not re.search(r'图5-\d+', text):
        continue
    for r_elem in p._element.findall(qn('w:r')):
        for t_elem in r_elem.findall(qn('w:t')):
            if t_elem.text and re.search(r'图5-\d+', t_elem.text):
                old_text = t_elem.text
                new_text = renumber_fig5_text(old_text)
                if old_text != new_text:
                    t_elem.text = new_text
                    rename_count += 1

print(f"  重编号了 {rename_count} 处图号引用")

# ============================================================
# STEP 5: 参考文献引用插入正文
# ============================================================
print("\n[STEP 5] 插入参考文献引用...")

ref_insertions = [
    # [1][2] Python编程语言
    ('选择Python作为后端主要开发语言', '[1][2]'),
    # [3][4] Flask框架
    ('Flask承担了Web服务器和应用层的核心角色', '[3][4]'),
    # [5][6] MySQL
    ('MySQL兼容标准SQL语法', '[5][6]'),
    # [7] Bootstrap
    ('Bootstrap是由Twitter团队开发', '[7]'),
    # [8] RESTful API
    ('系统采用RESTful API设计风格', '[8]'),
    # [9] Python数据分析 → 2.6节推荐算法段
    ('本项目的智能推荐模块采用TF-IDF结合余弦相似度', '[9]'),
    # [10] 软件工程
    ('从技术、经济和操作三个维度对项目的可行性', '[10]'),
    # [11] 范路桥 旅游可视化 → 放在国内研究现状段末
    ('大部分学术研究侧重于算法层面的理论创新', '[11]'),
    # [12] Yoon 国外旅游推荐
    ('Ricci等人在其著作中系统总结', '[12]'),
    # [13] 刘建国/林芷航 推荐系统综述
    ('刘建国等人在其综述文章中系统梳理', '[13]'),
    # [14][15] 赵鑫 深度学习+知识图谱
    ('赵鑫等人提出了一种融合深度学习和知识图谱', '[14][15]'),
]

for search_text, ref_text in ref_insertions:
    idx, result = add_superscript_ref_by_text(search_text, ref_text)
    if result:
        print(f"  [{idx}] 添加 {ref_text} → '{result[:45]}...'")
    else:
        print(f"  WARNING: 未找到 '{search_text[:30]}...'")

# ============================================================
# STEP 6: 保存
# ============================================================
print(f"\n[STEP 6] 保存到: {DST}")
doc.save(DST)
print("保存完成!")

# ============================================================
# STEP 7: 验证
# ============================================================
print("\n[STEP 7] 验证修改结果...")
doc2 = Document(DST)

ch4_figs = []
ch5_figs = []
for i, p in enumerate(doc2.paragraphs):
    text = p.text.strip()
    if re.match(r'^图4-\d+', text):
        ch4_figs.append((i, text))
    elif re.match(r'^图5-\d+', text):
        ch5_figs.append((i, text))

print(f"\n  第4章图片({len(ch4_figs)}张):")
for idx, f in ch4_figs:
    print(f"    [{idx}] {f}")

print(f"\n  第5章图片({len(ch5_figs)}张):")
for idx, f in ch5_figs:
    print(f"    [{idx}] {f}")

# Check for duplicate figure numbers
fig_nums = [f for _, f in ch5_figs]
dupes = [f for f in fig_nums if fig_nums.count(f) > 1]
if dupes:
    print(f"\n  ⚠ 重复图号: {set(dupes)}")
else:
    print(f"\n  ✓ 无重复图号")

new_headings = []
for i, p in enumerate(doc2.paragraphs):
    text = p.text.strip()
    if re.match(r'^4\.5\s', text) or re.match(r'^5\.2\.\d+\s', text) or re.match(r'^5\.3\.\d+\s', text):
        new_headings.append((i, text))

print(f"\n  新增标题({len(new_headings)}个):")
for idx, h in new_headings:
    print(f"    [{idx}] {h}")

ref_found = 0
ref_details = []
for i, p in enumerate(doc2.paragraphs):
    for r_elem in p._element.findall(qn('w:r')):
        rpr = r_elem.find(qn('w:rPr'))
        if rpr is not None:
            va = rpr.find(qn('w:vertAlign'))
            if va is not None and va.get(qn('w:val')) == 'superscript':
                t = r_elem.find(qn('w:t'))
                if t is not None and t.text and '[' in t.text:
                    ref_found += 1
                    ref_details.append(f"    [{i}] {t.text} ('{p.text.strip()[:45]}...')")

print(f"\n  上标参考文献引用({ref_found}处):")
for d in ref_details:
    print(d)

# Verify sequential figure numbers
ch5_nums = []
for _, f in ch5_figs:
    m = re.match(r'图5-(\d+)', f)
    if m:
        ch5_nums.append(int(m.group(1)))
expected = list(range(1, len(ch5_nums) + 1))
if ch5_nums == expected:
    print(f"\n  ✓ 第5章图号连续: 5-1 ~ 5-{len(ch5_nums)}")
else:
    print(f"\n  ⚠ 第5章图号不连续: {ch5_nums} (期望: {expected})")

print("\n" + "=" * 60)
print("全部修改完成!")
print(f"输出文件: {DST}")
print("=" * 60)
