from flask import Blueprint, render_template, redirect, url_for
from models import Post
from app import db
from forms import PostForm

main = Blueprint('main', __name__)

@main.route('/')
def home():
    posts = Post.query.all()
    return render_template('index.html', posts=posts)

#@main.route('/')
#def index():
#    posts = Post.query.order_by(Post.created_at.desc()).all()
#    return render_template('index.html', posts=posts)

@main.route('/new', methods=['GET', 'POST'])
def new_post():
    form = PostForm()
    if form.validate_on_submit():
        post = Post(title=form.title.data, content=form.content.data)
        db.session.add(post)
        db.session.commit()
        return redirect(url_for('main.home'))
    return render_template('new_post.html', form=form)
