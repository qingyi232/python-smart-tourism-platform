from flask import Blueprint, request, jsonify
from app.models import Hotel

hotel_bp = Blueprint('hotel', __name__)


@hotel_bp.route('/api/hotel', methods=['GET'])
def get_hotel_list():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 12, type=int)
    keyword = request.args.get('keyword', '')
    city = request.args.get('city', '')
    sort = request.args.get('sort', 'default')

    query = Hotel.query.filter_by(is_active=True)

    if keyword:
        query = query.filter(Hotel.name.like(f'%{keyword}%'))
    if city:
        query = query.filter(Hotel.city == city)

    if sort == 'price_asc':
        query = query.order_by(Hotel.price_min.asc())
    elif sort == 'price_desc':
        query = query.order_by(Hotel.price_min.desc())
    elif sort == 'rating':
        query = query.order_by(Hotel.rating.desc())
    else:
        query = query.order_by(Hotel.created_at.desc())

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


@hotel_bp.route('/api/hotel/<int:hotel_id>', methods=['GET'])
def get_hotel_detail(hotel_id):
    hotel = Hotel.query.get_or_404(hotel_id)
    return jsonify({'code': 200, 'data': hotel.to_dict()})
