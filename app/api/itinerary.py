from datetime import datetime
from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import Itinerary, ItineraryItem

itinerary_bp = Blueprint('itinerary', __name__)


@itinerary_bp.route('/api/itinerary', methods=['GET'])
@login_required
def get_itineraries():
    items = Itinerary.query.filter_by(user_id=current_user.id) \
        .order_by(Itinerary.created_at.desc()).all()
    return jsonify({'code': 200, 'data': [it.to_dict() for it in items]})


@itinerary_bp.route('/api/itinerary/<int:itinerary_id>', methods=['GET'])
@login_required
def get_itinerary_detail(itinerary_id):
    it = Itinerary.query.get_or_404(itinerary_id)
    if it.user_id != current_user.id:
        return jsonify({'code': 403, 'msg': '无权查看'})
    return jsonify({'code': 200, 'data': it.to_dict()})


@itinerary_bp.route('/api/itinerary', methods=['POST'])
@login_required
def create_itinerary():
    data = request.get_json()
    name = data.get('name', '')
    start_date = data.get('start_date')
    end_date = data.get('end_date')

    if not name:
        return jsonify({'code': 400, 'msg': '行程名称不能为空'})

    it = Itinerary(
        user_id=current_user.id,
        name=name,
        start_date=datetime.strptime(start_date, '%Y-%m-%d').date() if start_date else None,
        end_date=datetime.strptime(end_date, '%Y-%m-%d').date() if end_date else None
    )
    db.session.add(it)
    db.session.commit()

    return jsonify({'code': 200, 'msg': '创建成功', 'data': it.to_dict()})


@itinerary_bp.route('/api/itinerary/<int:itinerary_id>/item', methods=['POST'])
@login_required
def add_itinerary_item(itinerary_id):
    it = Itinerary.query.get_or_404(itinerary_id)
    if it.user_id != current_user.id:
        return jsonify({'code': 403, 'msg': '无权操作'})

    data = request.get_json()
    item = ItineraryItem(
        itinerary_id=itinerary_id,
        item_type=data.get('item_type', 'scenic'),
        item_id=data.get('item_id', 0),
        item_name=data.get('item_name', ''),
        day_number=data.get('day_number', 1),
        sort_order=data.get('sort_order', 0)
    )
    db.session.add(item)
    db.session.commit()

    return jsonify({'code': 200, 'msg': '添加成功', 'data': it.to_dict()})


@itinerary_bp.route('/api/itinerary/<int:itinerary_id>/item/<int:item_id>', methods=['DELETE'])
@login_required
def remove_itinerary_item(itinerary_id, item_id):
    it = Itinerary.query.get_or_404(itinerary_id)
    if it.user_id != current_user.id:
        return jsonify({'code': 403, 'msg': '无权操作'})

    item = ItineraryItem.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()

    return jsonify({'code': 200, 'msg': '删除成功', 'data': it.to_dict()})


@itinerary_bp.route('/api/itinerary/<int:itinerary_id>', methods=['DELETE'])
@login_required
def delete_itinerary(itinerary_id):
    it = Itinerary.query.get_or_404(itinerary_id)
    if it.user_id != current_user.id:
        return jsonify({'code': 403, 'msg': '无权操作'})

    db.session.delete(it)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '删除成功'})
