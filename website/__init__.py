from flask import Flask  # Import Flask module
from flask_sqlalchemy import SQLAlchemy  # Import SQLAlchemy module
from os import path  # Import path module for operating system paths
from flask_login import LoginManager  # Import LoginManager module
from config.data_reader import get_secret_key, get_db_uri  # Import functions from data_reader module

db = SQLAlchemy()  # Initialize SQLAlchemy instance

def create_app():
    app = Flask(__name__)  # Create Flask application
    app.config['SECRET_KEY'] = get_secret_key()  # Set SECRET_KEY from configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = get_db_uri()  # Set DATABASE_URI from configuration

    db.init_app(app)  # Initialize SQLAlchemy with the app

    # Import and register blueprints
    from .views import views
    from .auth import auth
    from .quiz import quiz
    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')
    app.register_blueprint(quiz, url_prefix='/')

    # Import and create database tables
    from .models import Users
    with app.app_context():
        db.create_all()

    # Initialize LoginManager
    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return Users.query.get(int(id))
    
    app.jinja_env.filters['letter'] = number_to_letter

    return app  # Return the configured Flask application


def number_to_letter(value):
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if 0 <= value < len(letters):
        return letters[value]
    else:
        return str(value)
  