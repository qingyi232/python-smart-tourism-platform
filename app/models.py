from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db


class User(UserMixin, db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(64), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), default='')
    avatar = db.Column(db.String(256), default='/static/images/default_avatar.svg')
    role = db.Column(db.String(10), default='user')  # user / admin
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)

    travel_notes = db.relationship('TravelNote', backref='author', lazy='dynamic')
    comments = db.relationship('Comment', backref='author', lazy='dynamic')
    orders = db.relationship('Order', backref='user', lazy='dynamic')
    behaviors = db.relationship('UserBehavior', backref='user', lazy='dynamic')
    favorites = db.relationship('Favorite', backref='user', lazy='dynamic')
    itineraries = db.relationship('Itinerary', backref='user', lazy='dynamic')
    feedbacks = db.relationship('Feedback', backref='user', lazy='dynamic')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'phone': self.phone,
            'avatar': self.avatar,
            'role': self.role,
            'is_active': self.is_active,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class ScenicSpot(db.Model):
    __tablename__ = 'scenic_spots'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(128), nullable=False, index=True)
    category = db.Column(db.String(64), default='自然风光')
    description = db.Column(db.Text, default='')
    address = db.Column(db.String(256), default='')
    province = db.Column(db.String(64), default='')
    city = db.Column(db.String(64), default='')
    price = db.Column(db.Float, default=0.0)
    rating = db.Column(db.Float, default=5.0)
    image_url = db.Column(db.String(256), default='/static/images/default_scenic.jpg')
    images = db.Column(db.Text, default='')
    visit_count = db.Column(db.Integer, default=0)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)

    behaviors = db.relationship('UserBehavior', backref='scenic_spot', lazy='dynamic')
    favorites = db.relationship('Favorite', backref='scenic_spot', lazy='dynamic')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'description': self.description,
            'address': self.address,
            'province': self.province,
            'city': self.city,
            'price': self.price,
            'rating': self.rating,
            'image_url': self.image_url,
            'images': self.images.split(',') if self.images else [],
            'visit_count': self.visit_count,
            'is_active': self.is_active,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class Hotel(db.Model):
    __tablename__ = 'hotels'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(128), nullable=False, index=True)
    description = db.Column(db.Text, default='')
    address = db.Column(db.String(256), default='')
    province = db.Column(db.String(64), default='')
    city = db.Column(db.String(64), default='')
    price_min = db.Column(db.Float, default=0.0)
    price_max = db.Column(db.Float, default=0.0)
    rating = db.Column(db.Float, default=5.0)
    image_url = db.Column(db.String(256), default='/static/images/default_hotel.jpg')
    phone = db.Column(db.String(20), default='')
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'address': self.address,
            'province': self.province,
            'city': self.city,
            'price_min': self.price_min,
            'price_max': self.price_max,
            'rating': self.rating,
            'image_url': self.image_url,
            'phone': self.phone,
            'is_active': self.is_active,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class Food(db.Model):
    __tablename__ = 'foods'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(128), nullable=False, index=True)
    category = db.Column(db.String(64), default='地方特色')
    description = db.Column(db.Text, default='')
    address = db.Column(db.String(256), default='')
    province = db.Column(db.String(64), default='')
    city = db.Column(db.String(64), default='')
    price = db.Column(db.Float, default=0.0)
    rating = db.Column(db.Float, default=5.0)
    image_url = db.Column(db.String(256), default='/static/images/default_food.jpg')
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category,
            'description': self.description,
            'address': self.address,
            'province': self.province,
            'city': self.city,
            'price': self.price,
            'rating': self.rating,
            'image_url': self.image_url,
            'is_active': self.is_active,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class TravelNote(db.Model):
    __tablename__ = 'travel_notes'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    images = db.Column(db.Text, default='')
    status = db.Column(db.String(20), default='pending')  # pending / approved / rejected
    view_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.now)

    comments = db.relationship('Comment', backref='travel_note', lazy='dynamic',
                               cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'author_name': self.author.username if self.author else '',
            'author_avatar': self.author.avatar if self.author else '',
            'title': self.title,
            'content': self.content,
            'images': self.images.split(',') if self.images else [],
            'status': self.status,
            'view_count': self.view_count,
            'comment_count': self.comments.count(),
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class Comment(db.Model):
    __tablename__ = 'comments'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    travel_note_id = db.Column(db.Integer, db.ForeignKey('travel_notes.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'author_name': self.author.username if self.author else '',
            'author_avatar': self.author.avatar if self.author else '',
            'travel_note_id': self.travel_note_id,
            'content': self.content,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class Order(db.Model):
    __tablename__ = 'orders'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    item_type = db.Column(db.String(20), nullable=False)  # scenic / hotel
    item_id = db.Column(db.Integer, nullable=False)
    item_name = db.Column(db.String(128), default='')
    date_start = db.Column(db.Date, nullable=True)
    date_end = db.Column(db.Date, nullable=True)
    guests = db.Column(db.Integer, default=1)
    amount = db.Column(db.Float, default=0.0)
    status = db.Column(db.String(20), default='pending')  # pending / confirmed / cancelled
    created_at = db.Column(db.DateTime, default=datetime.now)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'username': self.user.username if self.user else '',
            'item_type': self.item_type,
            'item_id': self.item_id,
            'item_name': self.item_name,
            'date_start': self.date_start.strftime('%Y-%m-%d') if self.date_start else '',
            'date_end': self.date_end.strftime('%Y-%m-%d') if self.date_end else '',
            'guests': self.guests,
            'amount': self.amount,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class Itinerary(db.Model):
    __tablename__ = 'itineraries'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(128), nullable=False)
    start_date = db.Column(db.Date, nullable=True)
    end_date = db.Column(db.Date, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.now)

    items = db.relationship('ItineraryItem', backref='itinerary', lazy='dynamic',
                            cascade='all, delete-orphan', order_by='ItineraryItem.day_number, ItineraryItem.sort_order')

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.name,
            'start_date': self.start_date.strftime('%Y-%m-%d') if self.start_date else '',
            'end_date': self.end_date.strftime('%Y-%m-%d') if self.end_date else '',
            'items': [item.to_dict() for item in self.items],
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class ItineraryItem(db.Model):
    __tablename__ = 'itinerary_items'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    itinerary_id = db.Column(db.Integer, db.ForeignKey('itineraries.id'), nullable=False)
    item_type = db.Column(db.String(20), nullable=False)  # scenic / hotel
    item_id = db.Column(db.Integer, nullable=False)
    item_name = db.Column(db.String(128), default='')
    day_number = db.Column(db.Integer, default=1)
    sort_order = db.Column(db.Integer, default=0)

    def to_dict(self):
        return {
            'id': self.id,
            'itinerary_id': self.itinerary_id,
            'item_type': self.item_type,
            'item_id': self.item_id,
            'item_name': self.item_name,
            'day_number': self.day_number,
            'sort_order': self.sort_order
        }


class UserBehavior(db.Model):
    __tablename__ = 'user_behaviors'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    scenic_id = db.Column(db.Integer, db.ForeignKey('scenic_spots.id'), nullable=False)
    action_type = db.Column(db.String(20), nullable=False)  # click / favorite / browse
    created_at = db.Column(db.DateTime, default=datetime.now)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'scenic_id': self.scenic_id,
            'action_type': self.action_type,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class Favorite(db.Model):
    __tablename__ = 'favorites'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    scenic_id = db.Column(db.Integer, db.ForeignKey('scenic_spots.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)

    __table_args__ = (db.UniqueConstraint('user_id', 'scenic_id', name='uq_user_scenic'),)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'scenic_id': self.scenic_id,
            'scenic_name': self.scenic_spot.name if self.scenic_spot else '',
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }


class Feedback(db.Model):
    __tablename__ = 'feedbacks'
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    rating = db.Column(db.Integer, default=5)
    content = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.now)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'username': self.user.username if self.user else '',
            'rating': self.rating,
            'content': self.content,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }
