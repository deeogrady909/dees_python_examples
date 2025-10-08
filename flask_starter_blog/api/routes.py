from flask import Blueprint, jsonify, request, abort
from models import Post, db

api = Blueprint('api', __name__)

# Get all posts
@api.route('/posts', methods=['GET'])
def get_posts():
    posts = Post.query.all()
    return jsonify([post.to_dict() for post in posts])

# Get number of posts
@api.route('/posts/number', methods=['GET'])
def get_posts_number():
    #posts = Post.query.all()
    #number_of_posts = len(posts)
    number_of_posts = Post.query.count() # use this instead of above to avoid loading all of the posts into memory
    return jsonify({'number of posts': number_of_posts})


# Get a specific post
@api.route('/posts/<int:id>', methods=['GET'])
def get_post(id):
    post = Post.query.get_or_404(id)
    return jsonify(post.to_dict())


# Create a new post
@api.route('/posts', methods=['POST'])
def create_post():
    data = request.get_json()
    if not data or not data.get('title') or not data.get('content'):
        return jsonify({'error': 'Title and content required'}), 400

    post = Post(title=data['title'], content=data['content'])
    db.session.add(post)
    db.session.commit()
    return jsonify(post.to_dict()), 201

# Update an existing post
@api.route('/posts/<int:id>', methods=['PUT'])
def update_post(id):
    post = Post.query.get_or_404(id)
    data = request.get_json()

    post.title = data.get('title', post.title)
    post.content = data.get('content', post.content)

    db.session.commit()
    return jsonify(post.to_dict())

# Delete a post
@api.route('/posts/<int:id>', methods=['DELETE'])
def delete_post(id):
    post = Post.query.get_or_404(id)
    db.session.delete(post)
    db.session.commit()
    return jsonify({'message': f'Post {id} deleted'})

