from flask import Blueprint, request, jsonify
from app import db
from app.models import Food

food_bp = Blueprint('food', __name__)


@food_bp.route('/api/food', methods=['GET'])
def get_food_list():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 12, type=int)
    category = request.args.get('category', '')
    keyword = request.args.get('keyword', '')
    city = request.args.get('city', '')
    sort = request.args.get('sort', 'default')

    query = Food.query.filter_by(is_active=True)

    if category:
        query = query.filter(Food.category == category)
    if keyword:
        query = query.filter(Food.name.like(f'%{keyword}%'))
    if city:
        query = query.filter(Food.city == city)

    if sort == 'price_asc':
        query = query.order_by(Food.price.asc())
    elif sort == 'price_desc':
        query = query.order_by(Food.price.desc())
    elif sort == 'rating':
        query = query.order_by(Food.rating.desc())
    else:
        query = query.order_by(Food.created_at.desc())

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


@food_bp.route('/api/food/categories', methods=['GET'])
def get_food_categories():
    cats = db.session.query(Food.category).distinct().all()
    return jsonify({'code': 200, 'data': [c[0] for c in cats if c[0]]})


@food_bp.route('/api/food/<int:food_id>', methods=['GET'])
def get_food_detail(food_id):
    food = Food.query.get_or_404(food_id)
    return jsonify({'code': 200, 'data': food.to_dict()})
