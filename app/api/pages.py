from flask import Blueprint, render_template, request, jsonify, redirect
from flask_login import login_required, current_user
from app import db
from app.models import Feedback

pages_bp = Blueprint('pages', __name__)


@pages_bp.route('/')
def index():
    if current_user.is_authenticated and current_user.role == 'admin':
        return redirect('/admin')
    return render_template('index.html')


@pages_bp.route('/destination')
def destination():
    return render_template('scenic/list.html')


@pages_bp.route('/scenic/<int:scenic_id>')
def scenic_detail(scenic_id):
    return render_template('scenic/detail.html', scenic_id=scenic_id)


@pages_bp.route('/food')
def food_list():
    return render_template('food/list.html')


@pages_bp.route('/food/<int:food_id>')
def food_detail(food_id):
    return render_template('food/detail.html', food_id=food_id)


@pages_bp.route('/hotel')
def hotel_list():
    return render_template('hotel/list.html')


@pages_bp.route('/hotel/<int:hotel_id>')
def hotel_detail(hotel_id):
    return render_template('hotel/detail.html', hotel_id=hotel_id)


@pages_bp.route('/travel_notes')
def travel_notes():
    return render_template('travel_note/list.html')


@pages_bp.route('/travel_note/<int:note_id>')
def travel_note_detail(note_id):
    return render_template('travel_note/detail.html', note_id=note_id)


@pages_bp.route('/travel_note/create')
@login_required
def travel_note_create():
    return render_template('travel_note/create.html')


@pages_bp.route('/itinerary')
@login_required
def itinerary_page():
    return render_template('itinerary/plan.html')


@pages_bp.route('/recommend')
def recommend_page():
    return render_template('recommend/index.html')


@pages_bp.route('/favorites')
@login_required
def favorites_page():
    return render_template('favorites.html')


@pages_bp.route('/orders')
@login_required
def orders_page():
    return render_template('orders.html')


@pages_bp.route('/feedback')
@login_required
def feedback_page():
    return render_template('feedback.html')


@pages_bp.route('/api/feedback', methods=['POST'])
@login_required
def submit_feedback():
    data = request.get_json()
    rating = data.get('rating', 5)
    content = data.get('content', '')
    if not content:
        return jsonify({'code': 400, 'msg': '反馈内容不能为空'})
    fb = Feedback(user_id=current_user.id, rating=rating, content=content)
    db.session.add(fb)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '感谢您的反馈'})
