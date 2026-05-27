from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import ScenicSpot, UserBehavior, Favorite

scenic_bp = Blueprint('scenic', __name__)


@scenic_bp.route('/api/scenic', methods=['GET'])
def get_scenic_list():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 12, type=int)
    category = request.args.get('category', '')
    keyword = request.args.get('keyword', '')
    province = request.args.get('province', '')
    sort = request.args.get('sort', 'default')

    query = ScenicSpot.query.filter_by(is_active=True)

    if category:
        query = query.filter(ScenicSpot.category == category)
    if keyword:
        query = query.filter(ScenicSpot.name.like(f'%{keyword}%'))
    if province:
        query = query.filter(ScenicSpot.province == province)

    if sort == 'price_asc':
        query = query.order_by(ScenicSpot.price.asc())
    elif sort == 'price_desc':
        query = query.order_by(ScenicSpot.price.desc())
    elif sort == 'rating':
        query = query.order_by(ScenicSpot.rating.desc())
    elif sort == 'visit':
        query = query.order_by(ScenicSpot.visit_count.desc())
    else:
        query = query.order_by(ScenicSpot.created_at.desc())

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


@scenic_bp.route('/api/scenic/hot', methods=['GET'])
def get_hot_scenic():
    limit = request.args.get('limit', 6, type=int)
    spots = ScenicSpot.query.filter_by(is_active=True) \
        .order_by(ScenicSpot.visit_count.desc()).limit(limit).all()
    return jsonify({'code': 200, 'data': [s.to_dict() for s in spots]})


@scenic_bp.route('/api/scenic/categories', methods=['GET'])
def get_categories():
    cats = db.session.query(ScenicSpot.category).distinct().all()
    return jsonify({'code': 200, 'data': [c[0] for c in cats if c[0]]})


@scenic_bp.route('/api/scenic/<int:scenic_id>', methods=['GET'])
def get_scenic_detail(scenic_id):
    spot = ScenicSpot.query.get_or_404(scenic_id)
    spot.visit_count += 1
    db.session.commit()

    if current_user.is_authenticated:
        behavior = UserBehavior(user_id=current_user.id, scenic_id=scenic_id, action_type='click')
        db.session.add(behavior)
        db.session.commit()

    data = spot.to_dict()
    if current_user.is_authenticated:
        fav = Favorite.query.filter_by(user_id=current_user.id, scenic_id=scenic_id).first()
        data['is_favorited'] = fav is not None
    else:
        data['is_favorited'] = False

    return jsonify({'code': 200, 'data': data})


@scenic_bp.route('/api/scenic/<int:scenic_id>/favorite', methods=['POST'])
@login_required
def toggle_favorite(scenic_id):
    fav = Favorite.query.filter_by(user_id=current_user.id, scenic_id=scenic_id).first()
    if fav:
        db.session.delete(fav)
        db.session.commit()
        return jsonify({'code': 200, 'msg': '取消收藏', 'data': {'is_favorited': False}})
    else:
        fav = Favorite(user_id=current_user.id, scenic_id=scenic_id)
        db.session.add(fav)
        behavior = UserBehavior(user_id=current_user.id, scenic_id=scenic_id, action_type='favorite')
        db.session.add(behavior)
        db.session.commit()
        return jsonify({'code': 200, 'msg': '收藏成功', 'data': {'is_favorited': True}})


@scenic_bp.route('/api/scenic/favorites', methods=['GET'])
@login_required
def get_favorites():
    favs = Favorite.query.filter_by(user_id=current_user.id).all()
    scenic_ids = [f.scenic_id for f in favs]
    spots = ScenicSpot.query.filter(ScenicSpot.id.in_(scenic_ids)).all() if scenic_ids else []
    return jsonify({'code': 200, 'data': [s.to_dict() for s in spots]})
