# -*- coding: utf-8 -*-
"""在第5章各部分插入核心代码片段"""
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph
from copy import deepcopy

SRC = r'f:\26毕设2\基于Python的智能旅游服务平台\2201010562-史越芬-智能旅游服务平台的设计(1) copy.docx'

def make_code_paragraph(doc, ref_para, title, code_lines):
    """在ref_para之后插入一个代码段落，格式与现有代码块一致"""
    new_p = OxmlElement('w:p')
    # 复制段落格式
    ref_pPr = ref_para._element.find(qn('w:pPr'))
    if ref_pPr is not None:
        new_pPr = deepcopy(ref_pPr)
        new_p.insert(0, new_pPr)
    else:
        new_pPr = OxmlElement('w:pPr')
        new_p.insert(0, new_pPr)

    def add_run(p_elem, text):
        r = OxmlElement('w:r')
        rPr = OxmlElement('w:rPr')
        rFonts = OxmlElement('w:rFonts')
        rFonts.set(qn('w:ascii'), 'Times New Roman')
        rFonts.set(qn('w:hAnsi'), 'Times New Roman')
        rFonts.set(qn('w:eastAsia'), '宋体')
        rPr.append(rFonts)
        sz = OxmlElement('w:sz')
        sz.set(qn('w:val'), '24')  # 12pt = 24 half-points
        rPr.append(sz)
        szCs = OxmlElement('w:szCs')
        szCs.set(qn('w:val'), '24')
        rPr.append(szCs)
        r.append(rPr)
        t = OxmlElement('w:t')
        t.set(qn('xml:space'), 'preserve')
        t.text = text
        r.append(t)
        p_elem.append(r)

    # 标题 run
    add_run(new_p, title)
    # 代码行
    for line in code_lines:
        add_run(new_p, '\n')
        add_run(new_p, line)

    ref_para._element.addnext(new_p)
    return new_p

# 定义要插入的代码块：(段落索引, 标题, 代码行列表)
# 从下往上插入以避免索引偏移
INSERTIONS = [
    # 5.3 数据统计 - after [283]
    (283, '数据统计接口的核心代码如下：', [
        "@admin_bp.route('/api/admin/stats/daily_register')",
        "@admin_required",
        "def daily_register_stats():",
        "    result = []",
        "    for i in range(6, -1, -1):",
        "        date = datetime.now().date() - timedelta(days=i)",
        "        count = User.query.filter(User.created_at >= date).count()",
        "        result.append({'date': date.strftime('%m-%d'), 'count': count})",
        "    return jsonify({'code': 200, 'data': result})",
    ]),
    # 5.3 游记审核 - after [280]
    (280, '游记审核接口的核心代码如下：', [
        "@admin_bp.route('/api/admin/travel_notes/<int:note_id>/review', methods=['POST'])",
        "@admin_required",
        "def review_note(note_id):",
        "    note = TravelNote.query.get_or_404(note_id)",
        "    data = request.get_json()",
        "    note.status = data.get('status', 'approved')",
        "    db.session.commit()",
        "    return jsonify({'code': 200, 'msg': '审核完成', 'data': note.to_dict()})",
    ]),
    # 5.3 订单确认 - after [277]
    (277, '订单确认接口的核心代码如下：', [
        "@admin_bp.route('/api/admin/orders/<int:order_id>/confirm', methods=['POST'])",
        "@admin_required",
        "def confirm_order(order_id):",
        "    order = Order.query.get_or_404(order_id)",
        "    order.status = 'confirmed'",
        "    db.session.commit()",
        "    return jsonify({'code': 200, 'msg': '确认成功', 'data': order.to_dict()})",
    ]),
    # 5.3 用户管理 - after [273]
    (273, '用户启禁用接口的核心代码如下：', [
        "@admin_bp.route('/api/admin/users/<int:user_id>/toggle', methods=['POST'])",
        "@admin_required",
        "def toggle_user(user_id):",
        "    user = User.query.get_or_404(user_id)",
        "    user.is_active = not user.is_active",
        "    db.session.commit()",
        "    status = '启用' if user.is_active else '禁用'",
        "    return jsonify({'code': 200, 'msg': f'已{status}用户'})",
    ]),
    # 5.3 景点管理 - after [270]
    (270, '景点添加接口的核心代码如下：', [
        "@admin_bp.route('/api/admin/scenic', methods=['POST'])",
        "@admin_required",
        "def admin_create_scenic():",
        "    data = request.get_json()",
        "    spot = ScenicSpot(name=data['name'], category=data.get('category'),",
        "        province=data.get('province'), city=data.get('city'),",
        "        price=data.get('price', 0), rating=data.get('rating', 5.0))",
        "    db.session.add(spot)",
        "    db.session.commit()",
        "    return jsonify({'code': 200, 'msg': '添加成功', 'data': spot.to_dict()})",
    ]),
    # 5.3 仪表盘 - after [267]
    (267, '仪表盘统计接口的核心代码如下：', [
        "@admin_bp.route('/api/admin/stats/overview')",
        "@admin_required",
        "def get_overview():",
        "    return jsonify({'code': 200, 'data': {",
        "        'user_count': User.query.filter_by(role='user').count(),",
        "        'scenic_count': ScenicSpot.query.count(),",
        "        'hotel_count': Hotel.query.count(),",
        "        'order_count': Order.query.count()",
        "    }})",
    ]),
    # 5.2 订单创建 - after [222]
    (222, '订单创建接口的核心代码如下：', [
        "@order_bp.route('/api/order', methods=['POST'])",
        "@login_required",
        "def create_order():",
        "    data = request.get_json()",
        "    order = Order(user_id=current_user.id, item_type=data['item_type'],",
        "        item_name=data['item_name'], amount=data.get('amount', 0),",
        "        status='pending')",
        "    db.session.add(order)",
        "    db.session.commit()",
        "    return jsonify({'code': 200, 'msg': '预订成功', 'data': order.to_dict()})",
    ]),
]

def main():
    doc = Document(SRC)
    paras = doc.paragraphs

    # 从下往上插入
    for idx, title, code_lines in INSERTIONS:
        ref = paras[idx]
        make_code_paragraph(doc, ref, title, code_lines)
        print(f'[OK] 在段落[{idx}]后插入: {title[:20]}...')

    doc.save(SRC)
    print(f'\n保存完成: {SRC}')

if __name__ == '__main__':
    main()
