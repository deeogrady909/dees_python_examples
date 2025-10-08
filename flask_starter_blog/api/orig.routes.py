from flask import Blueprint, jsonify
from models import Post

api = Blueprint('api', __name__)

@api.route('/posts')
def get_posts():
    posts = Post.query.all()
    return jsonify([{'id': p.id, 'title': p.title, 'content': p.content} for p in posts])
