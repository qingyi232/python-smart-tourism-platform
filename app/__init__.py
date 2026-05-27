import os
from flask import Flask, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_cors import CORS

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'auth.login_page'


def create_app():
    app = Flask(__name__,
                template_folder=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'templates'),
                static_folder=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'static'))

    from app.config import Config
    app.config.from_object(Config)

    os.makedirs(app.config.get('UPLOAD_FOLDER', 'static/uploads'), exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)
    CORS(app)

    from app.models import User
    from flask import request as flask_request

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    @login_manager.unauthorized_handler
    def unauthorized():
        if flask_request.path.startswith('/api/'):
            return {'code': 401, 'msg': '请先登录'}, 200
        return redirect(url_for('auth.login_page'))

    from app.api.auth import auth_bp
    from app.api.scenic import scenic_bp
    from app.api.hotel import hotel_bp
    from app.api.food import food_bp
    from app.api.travel_note import travel_note_bp
    from app.api.itinerary import itinerary_bp
    from app.api.order import order_bp
    from app.api.recommend import recommend_bp
    from app.api.admin import admin_bp
    from app.api.pages import pages_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(scenic_bp)
    app.register_blueprint(hotel_bp)
    app.register_blueprint(food_bp)
    app.register_blueprint(travel_note_bp)
    app.register_blueprint(itinerary_bp)
    app.register_blueprint(order_bp)
    app.register_blueprint(recommend_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(pages_bp)

    with app.app_context():
        db.create_all()

    return app
