from flask import Blueprint, request, jsonify, render_template, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from app.models import User

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/login', methods=['GET'])
def login_page():
    if current_user.is_authenticated:
        if current_user.role == 'admin':
            return redirect('/admin')
        return redirect(url_for('pages.index'))
    return render_template('auth/login.html')


@auth_bp.route('/register', methods=['GET'])
def register_page():
    if current_user.is_authenticated:
        return redirect(url_for('pages.index'))
    return render_template('auth/register.html')


@auth_bp.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username', '')
    password = data.get('password', '')

    if not username or not password:
        return jsonify({'code': 400, 'msg': '用户名和密码不能为空'})

    user = User.query.filter_by(username=username).first()
    if user is None or not user.check_password(password):
        return jsonify({'code': 401, 'msg': '用户名或密码错误'})

    if not user.is_active:
        return jsonify({'code': 403, 'msg': '账户已被禁用，请联系管理员'})

    login_user(user, remember=True)
    return jsonify({'code': 200, 'msg': '登录成功', 'data': user.to_dict()})


@auth_bp.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username', '')
    password = data.get('password', '')
    email = data.get('email', '')
    phone = data.get('phone', '')

    if not username or not password or not email:
        return jsonify({'code': 400, 'msg': '用户名、密码和邮箱不能为空'})

    if len(username) < 2 or len(username) > 20:
        return jsonify({'code': 400, 'msg': '用户名长度需在2-20个字符之间'})

    if len(password) < 6:
        return jsonify({'code': 400, 'msg': '密码长度不能少于6位'})

    if User.query.filter_by(username=username).first():
        return jsonify({'code': 400, 'msg': '用户名已存在'})

    if User.query.filter_by(email=email).first():
        return jsonify({'code': 400, 'msg': '邮箱已被注册'})

    user = User(username=username, email=email, phone=phone)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()

    login_user(user, remember=True)
    return jsonify({'code': 200, 'msg': '注册成功', 'data': user.to_dict()})


@auth_bp.route('/api/auth/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return jsonify({'code': 200, 'msg': '退出成功'})


@auth_bp.route('/api/auth/current_user', methods=['GET'])
def get_current_user():
    if current_user.is_authenticated:
        return jsonify({'code': 200, 'data': current_user.to_dict()})
    return jsonify({'code': 401, 'msg': '未登录'})


@auth_bp.route('/api/auth/profile', methods=['PUT'])
@login_required
def update_profile():
    data = request.get_json()
    if 'email' in data:
        existing = User.query.filter(User.email == data['email'], User.id != current_user.id).first()
        if existing:
            return jsonify({'code': 400, 'msg': '邮箱已被使用'})
        current_user.email = data['email']
    if 'phone' in data:
        current_user.phone = data['phone']
    if 'avatar' in data:
        current_user.avatar = data['avatar']
    db.session.commit()
    return jsonify({'code': 200, 'msg': '更新成功', 'data': current_user.to_dict()})
