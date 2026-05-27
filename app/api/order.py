from datetime import datetime
from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import Order

order_bp = Blueprint('order', __name__)


@order_bp.route('/api/order', methods=['GET'])
@login_required
def get_orders():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    query = Order.query.filter_by(user_id=current_user.id)
    query = query.order_by(Order.created_at.desc())
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    items = [item.to_dict() for item in pagination.items]

    return jsonify({
        'code': 200,
        'data': {
            'items': items,
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }
    })


@order_bp.route('/api/order', methods=['POST'])
@login_required
def create_order():
    data = request.get_json()
    item_type = data.get('item_type', '')
    item_id = data.get('item_id', 0)
    item_name = data.get('item_name', '')
    date_start = data.get('date_start')
    date_end = data.get('date_end')
    guests = data.get('guests', 1)
    amount = data.get('amount', 0.0)

    if not item_type or not item_id:
        return jsonify({'code': 400, 'msg': '参数不完整'})

    order = Order(
        user_id=current_user.id,
        item_type=item_type,
        item_id=item_id,
        item_name=item_name,
        date_start=datetime.strptime(date_start, '%Y-%m-%d').date() if date_start else None,
        date_end=datetime.strptime(date_end, '%Y-%m-%d').date() if date_end else None,
        guests=guests,
        amount=amount,
        status='pending'
    )
    db.session.add(order)
    db.session.commit()

    return jsonify({'code': 200, 'msg': '预订成功', 'data': order.to_dict()})


@order_bp.route('/api/order/<int:order_id>/cancel', methods=['POST'])
@login_required
def cancel_order(order_id):
    order = Order.query.get_or_404(order_id)
    if order.user_id != current_user.id:
        return jsonify({'code': 403, 'msg': '无权操作'})

    order.status = 'cancelled'
    db.session.commit()
    return jsonify({'code': 200, 'msg': '取消成功', 'data': order.to_dict()})
