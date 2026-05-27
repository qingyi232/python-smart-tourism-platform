from datetime import datetime, timedelta
from flask import Blueprint, request, jsonify, render_template
from flask_login import login_required, current_user
from functools import wraps
from app import db
from app.models import (User, ScenicSpot, Hotel, Food, TravelNote,
                        Comment, Order, UserBehavior, Feedback)

admin_bp = Blueprint('admin', __name__)


def admin_required(f):
    @wraps(f)
    @login_required
    def decorated(*args, **kwargs):
        if current_user.role != 'admin':
            return jsonify({'code': 403, 'msg': '需要管理员权限'})
        return f(*args, **kwargs)
    return decorated


@admin_bp.route('/admin')
@admin_bp.route('/admin/')
@login_required
def admin_index():
    if current_user.role != 'admin':
        return '无权访问', 403
    return render_template('admin/dashboard.html')


@admin_bp.route('/admin/users')
@login_required
def admin_users_page():
    if current_user.role != 'admin':
        return '无权访问', 403
    return render_template('admin/users.html')


@admin_bp.route('/admin/scenic')
@login_required
def admin_scenic_page():
    if current_user.role != 'admin':
        return '无权访问', 403
    return render_template('admin/scenic.html')


@admin_bp.route('/admin/hotels')
@login_required
def admin_hotels_page():
    if current_user.role != 'admin':
        return '无权访问', 403
    return render_template('admin/hotels.html')


@admin_bp.route('/admin/foods')
@login_required
def admin_foods_page():
    if current_user.role != 'admin':
        return '无权访问', 403
    return render_template('admin/foods.html')


@admin_bp.route('/admin/travel_notes')
@login_required
def admin_notes_page():
    if current_user.role != 'admin':
        return '无权访问', 403
    return render_template('admin/travel_notes.html')


@admin_bp.route('/admin/comments')
@login_required
def admin_comments_page():
    if current_user.role != 'admin':
        return '无权访问', 403
    return render_template('admin/comments.html')


@admin_bp.route('/admin/orders')
@login_required
def admin_orders_page():
    if current_user.role != 'admin':
        return '无权访问', 403
    return render_template('admin/orders.html')


@admin_bp.route('/admin/stats')
@login_required
def admin_stats_page():
    if current_user.role != 'admin':
        return '无权访问', 403
    return render_template('admin/stats.html')


@admin_bp.route('/admin/feedbacks')
@login_required
def admin_feedbacks_page():
    if current_user.role != 'admin':
        return '无权访问', 403
    return render_template('admin/feedbacks.html')


# ========== 用户管理 API ==========
@admin_bp.route('/api/admin/users', methods=['GET'])
@admin_required
def get_users():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    keyword = request.args.get('keyword', '')

    query = User.query
    if keyword:
        query = query.filter(User.username.like(f'%{keyword}%'))
    query = query.order_by(User.created_at.desc())

    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        'code': 200,
        'data': {
            'items': [u.to_dict() for u in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }
    })


@admin_bp.route('/api/admin/users/<int:user_id>/toggle', methods=['POST'])
@admin_required
def toggle_user(user_id):
    user = User.query.get_or_404(user_id)
    if user.role == 'admin':
        return jsonify({'code': 400, 'msg': '不能禁用管理员'})
    user.is_active = not user.is_active
    db.session.commit()
    status = '启用' if user.is_active else '禁用'
    return jsonify({'code': 200, 'msg': f'已{status}用户', 'data': user.to_dict()})


@admin_bp.route('/api/admin/users/<int:user_id>/behaviors', methods=['GET'])
@admin_required
def get_user_behaviors(user_id):
    behaviors = UserBehavior.query.filter_by(user_id=user_id) \
        .order_by(UserBehavior.created_at.desc()).limit(50).all()
    return jsonify({'code': 200, 'data': [b.to_dict() for b in behaviors]})


# ========== 景点管理 API ==========
@admin_bp.route('/api/admin/scenic', methods=['GET'])
@admin_required
def admin_get_scenic():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    keyword = request.args.get('keyword', '')

    query = ScenicSpot.query
    if keyword:
        query = query.filter(ScenicSpot.name.like(f'%{keyword}%'))
    query = query.order_by(ScenicSpot.created_at.desc())

    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        'code': 200,
        'data': {
            'items': [s.to_dict() for s in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }
    })


@admin_bp.route('/api/admin/scenic', methods=['POST'])
@admin_required
def admin_create_scenic():
    data = request.get_json()
    spot = ScenicSpot(
        name=data.get('name', ''),
        category=data.get('category', '自然风光'),
        description=data.get('description', ''),
        address=data.get('address', ''),
        province=data.get('province', ''),
        city=data.get('city', ''),
        price=data.get('price', 0),
        rating=data.get('rating', 5.0),
        image_url=data.get('image_url', '/static/images/default_scenic.jpg')
    )
    db.session.add(spot)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '添加成功', 'data': spot.to_dict()})


@admin_bp.route('/api/admin/scenic/<int:scenic_id>', methods=['PUT'])
@admin_required
def admin_update_scenic(scenic_id):
    spot = ScenicSpot.query.get_or_404(scenic_id)
    data = request.get_json()
    for key in ['name', 'category', 'description', 'address', 'province', 'city',
                'price', 'rating', 'image_url', 'is_active']:
        if key in data:
            setattr(spot, key, data[key])
    db.session.commit()
    return jsonify({'code': 200, 'msg': '更新成功', 'data': spot.to_dict()})


@admin_bp.route('/api/admin/scenic/<int:scenic_id>', methods=['DELETE'])
@admin_required
def admin_delete_scenic(scenic_id):
    spot = ScenicSpot.query.get_or_404(scenic_id)
    db.session.delete(spot)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '删除成功'})


# ========== 酒店管理 API ==========
@admin_bp.route('/api/admin/hotels', methods=['GET'])
@admin_required
def admin_get_hotels():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    keyword = request.args.get('keyword', '')

    query = Hotel.query
    if keyword:
        query = query.filter(Hotel.name.like(f'%{keyword}%'))
    query = query.order_by(Hotel.created_at.desc())
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        'code': 200,
        'data': {
            'items': [h.to_dict() for h in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }
    })


@admin_bp.route('/api/admin/hotels', methods=['POST'])
@admin_required
def admin_create_hotel():
    data = request.get_json()
    hotel = Hotel(
        name=data.get('name', ''),
        description=data.get('description', ''),
        address=data.get('address', ''),
        province=data.get('province', ''),
        city=data.get('city', ''),
        price_min=data.get('price_min', 0),
        price_max=data.get('price_max', 0),
        rating=data.get('rating', 5.0),
        image_url=data.get('image_url', '/static/images/default_hotel.jpg'),
        phone=data.get('phone', '')
    )
    db.session.add(hotel)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '添加成功', 'data': hotel.to_dict()})


@admin_bp.route('/api/admin/hotels/<int:hotel_id>', methods=['PUT'])
@admin_required
def admin_update_hotel(hotel_id):
    hotel = Hotel.query.get_or_404(hotel_id)
    data = request.get_json()
    for key in ['name', 'description', 'address', 'province', 'city',
                'price_min', 'price_max', 'rating', 'image_url', 'phone', 'is_active']:
        if key in data:
            setattr(hotel, key, data[key])
    db.session.commit()
    return jsonify({'code': 200, 'msg': '更新成功', 'data': hotel.to_dict()})


@admin_bp.route('/api/admin/hotels/<int:hotel_id>', methods=['DELETE'])
@admin_required
def admin_delete_hotel(hotel_id):
    hotel = Hotel.query.get_or_404(hotel_id)
    db.session.delete(hotel)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '删除成功'})


# ========== 美食管理 API ==========
@admin_bp.route('/api/admin/foods', methods=['GET'])
@admin_required
def admin_get_foods():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    keyword = request.args.get('keyword', '')

    query = Food.query
    if keyword:
        query = query.filter(Food.name.like(f'%{keyword}%'))
    query = query.order_by(Food.created_at.desc())
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        'code': 200,
        'data': {
            'items': [f.to_dict() for f in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }
    })


@admin_bp.route('/api/admin/foods', methods=['POST'])
@admin_required
def admin_create_food():
    data = request.get_json()
    food = Food(
        name=data.get('name', ''),
        category=data.get('category', '地方特色'),
        description=data.get('description', ''),
        address=data.get('address', ''),
        province=data.get('province', ''),
        city=data.get('city', ''),
        price=data.get('price', 0),
        rating=data.get('rating', 5.0),
        image_url=data.get('image_url', '/static/images/default_food.jpg')
    )
    db.session.add(food)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '添加成功', 'data': food.to_dict()})


@admin_bp.route('/api/admin/foods/<int:food_id>', methods=['PUT'])
@admin_required
def admin_update_food(food_id):
    food = Food.query.get_or_404(food_id)
    data = request.get_json()
    for key in ['name', 'category', 'description', 'address', 'province', 'city',
                'price', 'rating', 'image_url', 'is_active']:
        if key in data:
            setattr(food, key, data[key])
    db.session.commit()
    return jsonify({'code': 200, 'msg': '更新成功', 'data': food.to_dict()})


@admin_bp.route('/api/admin/foods/<int:food_id>', methods=['DELETE'])
@admin_required
def admin_delete_food(food_id):
    food = Food.query.get_or_404(food_id)
    db.session.delete(food)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '删除成功'})


# ========== 内容管理 API ==========
@admin_bp.route('/api/admin/travel_notes', methods=['GET'])
@admin_required
def admin_get_notes():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    status = request.args.get('status', '')

    query = TravelNote.query
    if status:
        query = query.filter(TravelNote.status == status)
    query = query.order_by(TravelNote.created_at.desc())
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        'code': 200,
        'data': {
            'items': [n.to_dict() for n in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }
    })


@admin_bp.route('/api/admin/travel_notes/<int:note_id>/review', methods=['POST'])
@admin_required
def review_note(note_id):
    note = TravelNote.query.get_or_404(note_id)
    data = request.get_json()
    note.status = data.get('status', 'approved')
    db.session.commit()
    return jsonify({'code': 200, 'msg': '审核完成', 'data': note.to_dict()})


@admin_bp.route('/api/admin/travel_notes/<int:note_id>', methods=['DELETE'])
@admin_required
def admin_delete_note(note_id):
    note = TravelNote.query.get_or_404(note_id)
    db.session.delete(note)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '删除成功'})


@admin_bp.route('/api/admin/comments', methods=['GET'])
@admin_required
def admin_get_comments():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)

    query = Comment.query.order_by(Comment.created_at.desc())
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        'code': 200,
        'data': {
            'items': [c.to_dict() for c in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }
    })


@admin_bp.route('/api/admin/comments/<int:comment_id>', methods=['DELETE'])
@admin_required
def admin_delete_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    db.session.delete(comment)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '删除成功'})


# ========== 订单管理 API ==========
@admin_bp.route('/api/admin/orders', methods=['GET'])
@admin_required
def admin_get_orders():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    status = request.args.get('status', '')

    query = Order.query
    if status:
        query = query.filter(Order.status == status)
    query = query.order_by(Order.created_at.desc())
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        'code': 200,
        'data': {
            'items': [o.to_dict() for o in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }
    })


@admin_bp.route('/api/admin/orders/<int:order_id>/confirm', methods=['POST'])
@admin_required
def confirm_order(order_id):
    order = Order.query.get_or_404(order_id)
    order.status = 'confirmed'
    db.session.commit()
    return jsonify({'code': 200, 'msg': '确认成功', 'data': order.to_dict()})


# ========== 反馈管理 API ==========
@admin_bp.route('/api/admin/feedbacks', methods=['GET'])
@admin_required
def admin_get_feedbacks():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    query = Feedback.query.order_by(Feedback.created_at.desc())
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        'code': 200,
        'data': {
            'items': [f.to_dict() for f in pagination.items],
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page
        }
    })


# ========== 数据统计 API ==========
@admin_bp.route('/api/admin/stats/overview', methods=['GET'])
@admin_required
def get_overview():
    user_count = User.query.filter_by(role='user').count()
    scenic_count = ScenicSpot.query.count()
    note_count = TravelNote.query.count()
    order_count = Order.query.count()
    hotel_count = Hotel.query.count()
    food_count = Food.query.count()

    return jsonify({
        'code': 200,
        'data': {
            'user_count': user_count,
            'scenic_count': scenic_count,
            'note_count': note_count,
            'order_count': order_count,
            'hotel_count': hotel_count,
            'food_count': food_count
        }
    })


@admin_bp.route('/api/admin/stats/daily_register', methods=['GET'])
@admin_required
def daily_register_stats():
    days = request.args.get('days', 7, type=int)
    result = []
    for i in range(days - 1, -1, -1):
        date = datetime.now().date() - timedelta(days=i)
        next_date = date + timedelta(days=1)
        count = User.query.filter(
            User.created_at >= datetime.combine(date, datetime.min.time()),
            User.created_at < datetime.combine(next_date, datetime.min.time())
        ).count()
        result.append({'date': date.strftime('%m-%d'), 'count': count})

    return jsonify({'code': 200, 'data': result})


@admin_bp.route('/api/admin/stats/hot_scenic', methods=['GET'])
@admin_required
def hot_scenic_stats():
    limit = request.args.get('limit', 10, type=int)
    spots = ScenicSpot.query.order_by(ScenicSpot.visit_count.desc()).limit(limit).all()
    result = [{'name': s.name, 'visit_count': s.visit_count} for s in spots]
    return jsonify({'code': 200, 'data': result})


@admin_bp.route('/api/admin/stats/daily_notes', methods=['GET'])
@admin_required
def daily_notes_stats():
    days = request.args.get('days', 7, type=int)
    result = []
    for i in range(days - 1, -1, -1):
        date = datetime.now().date() - timedelta(days=i)
        next_date = date + timedelta(days=1)
        count = TravelNote.query.filter(
            TravelNote.created_at >= datetime.combine(date, datetime.min.time()),
            TravelNote.created_at < datetime.combine(next_date, datetime.min.time())
        ).count()
        result.append({'date': date.strftime('%m-%d'), 'count': count})

    return jsonify({'code': 200, 'data': result})
