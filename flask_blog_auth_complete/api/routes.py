from flask import Blueprint, request, jsonify, abort
from app import db
from models import Post, User

api = Blueprint('api', __name__)

def authenticate():
    token = request.headers.get('Authorization')
    if not token:
        abort(401, description="Token required")
    user = User.query.filter_by(token=token).first()
    if not user:
        abort(403, description="Invalid token")
    return user

@api.route('/posts', methods=['GET'])
def get_posts():
    posts = Post.query.all()
    return jsonify([{'title': p.title, 'content': p.content} for p in posts])

@api.route('/posts', methods=['POST'])
def create_post():
    authenticate()
    data = request.get_json()
    post = Post(title=data['title'], content=data['content'])
    db.session.add(post)
    db.session.commit()
    return jsonify({'message': 'Post created'}), 201

@api.route('/posts/number', methods=['GET'])
def get_posts_number():
    return jsonify({'number of posts': Post.query.count()})
