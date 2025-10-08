from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from config import Config


db = SQLAlchemy()
csrf = CSRFProtect()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    csrf.init_app(app)

    from models import Post
    from routes import main
    from api.routes import api
    csrf.exempt(api)

    app.register_blueprint(main)
    app.register_blueprint(api, url_prefix='/api')

    with app.app_context():
        db.create_all()

    return app
