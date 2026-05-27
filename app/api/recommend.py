from flask import Blueprint, request, jsonify
from flask_login import current_user
from app.services.recommend import RecommendService

recommend_bp = Blueprint('recommend', __name__)


@recommend_bp.route('/api/recommend', methods=['GET'])
def get_recommendations():
    limit = request.args.get('limit', 6, type=int)

    if current_user.is_authenticated:
        items = RecommendService.get_personalized_recommendations(current_user.id, limit)
    else:
        items = RecommendService.get_popular_recommendations(limit)

    return jsonify({'code': 200, 'data': items})


@recommend_bp.route('/api/recommend/similar/<int:scenic_id>', methods=['GET'])
def get_similar(scenic_id):
    limit = request.args.get('limit', 4, type=int)
    items = RecommendService.get_similar_scenic(scenic_id, limit)
    return jsonify({'code': 200, 'data': items})
