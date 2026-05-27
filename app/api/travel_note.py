import os
from flask import Blueprint, request, jsonify, current_app
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename
from app import db
from app.models import TravelNote, Comment

travel_note_bp = Blueprint('travel_note', __name__)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@travel_note_bp.route('/api/travel_note', methods=['GET'])
def get_travel_notes():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    keyword = request.args.get('keyword', '')
    user_only = request.args.get('user_only', '0')

    query = TravelNote.query.filter_by(status='approved')

    if user_only == '1' and current_user.is_authenticated:
        query = TravelNote.query.filter_by(user_id=current_user.id)

    if keyword:
        query = query.filter(TravelNote.title.like(f'%{keyword}%'))

    query = query.order_by(TravelNote.created_at.desc())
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


@travel_note_bp.route('/api/travel_note/<int:note_id>', methods=['GET'])
def get_travel_note_detail(note_id):
    note = TravelNote.query.get_or_404(note_id)
    note.view_count += 1
    db.session.commit()

    data = note.to_dict()
    comments = Comment.query.filter_by(travel_note_id=note_id) \
        .order_by(Comment.created_at.desc()).all()
    data['comments'] = [c.to_dict() for c in comments]

    return jsonify({'code': 200, 'data': data})


@travel_note_bp.route('/api/travel_note', methods=['POST'])
@login_required
def create_travel_note():
    data = request.get_json()
    title = data.get('title', '')
    content = data.get('content', '')
    images = data.get('images', '')

    if not title or not content:
        return jsonify({'code': 400, 'msg': '标题和内容不能为空'})

    note = TravelNote(
        user_id=current_user.id,
        title=title,
        content=content,
        images=images,
        status='pending'
    )
    db.session.add(note)
    db.session.commit()

    return jsonify({'code': 200, 'msg': '发布成功，等待审核', 'data': note.to_dict()})


@travel_note_bp.route('/api/travel_note/<int:note_id>', methods=['PUT'])
@login_required
def update_travel_note(note_id):
    note = TravelNote.query.get_or_404(note_id)
    if note.user_id != current_user.id and current_user.role != 'admin':
        return jsonify({'code': 403, 'msg': '无权修改'})

    data = request.get_json()
    if 'title' in data:
        note.title = data['title']
    if 'content' in data:
        note.content = data['content']
    if 'images' in data:
        note.images = data['images']
    note.status = 'pending'
    db.session.commit()

    return jsonify({'code': 200, 'msg': '修改成功', 'data': note.to_dict()})


@travel_note_bp.route('/api/travel_note/<int:note_id>', methods=['DELETE'])
@login_required
def delete_travel_note(note_id):
    note = TravelNote.query.get_or_404(note_id)
    if note.user_id != current_user.id and current_user.role != 'admin':
        return jsonify({'code': 403, 'msg': '无权删除'})

    db.session.delete(note)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '删除成功'})


@travel_note_bp.route('/api/comment', methods=['POST'])
@login_required
def create_comment():
    data = request.get_json()
    note_id = data.get('travel_note_id')
    content = data.get('content', '')

    if not note_id or not content:
        return jsonify({'code': 400, 'msg': '参数不完整'})

    note = TravelNote.query.get_or_404(note_id)

    comment = Comment(
        user_id=current_user.id,
        travel_note_id=note_id,
        content=content
    )
    db.session.add(comment)
    db.session.commit()

    return jsonify({'code': 200, 'msg': '评论成功', 'data': comment.to_dict()})


@travel_note_bp.route('/api/comment/<int:comment_id>', methods=['DELETE'])
@login_required
def delete_comment(comment_id):
    comment = Comment.query.get_or_404(comment_id)
    if comment.user_id != current_user.id and current_user.role != 'admin':
        return jsonify({'code': 403, 'msg': '无权删除'})

    db.session.delete(comment)
    db.session.commit()
    return jsonify({'code': 200, 'msg': '删除成功'})


@travel_note_bp.route('/api/upload', methods=['POST'])
@login_required
def upload_image():
    if 'file' not in request.files:
        return jsonify({'code': 400, 'msg': '没有文件'})

    file = request.files['file']
    if file.filename == '':
        return jsonify({'code': 400, 'msg': '未选择文件'})

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        import time
        filename = f"{int(time.time())}_{filename}"
        upload_dir = current_app.config['UPLOAD_FOLDER']
        os.makedirs(upload_dir, exist_ok=True)
        filepath = os.path.join(upload_dir, filename)
        file.save(filepath)
        url = f'/static/uploads/{filename}'
        return jsonify({'code': 200, 'msg': '上传成功', 'data': {'url': url}})

    return jsonify({'code': 400, 'msg': '不支持的文件格式'})
