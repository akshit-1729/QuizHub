from . import db  # Import database instance
from flask_login import UserMixin  # Import UserMixin for user-related functionality
from sqlalchemy.sql import func  # Import func for SQL functions
from quiz_container.questions import Serializer  # Import custom Serializer class

class Users(db.Model, UserMixin):
    # Define Users model
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(300))
    first_name = db.Column(db.String(150))

class Quiz(db.Model):
    # Define Quiz model
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    quiz_name = db.Column(db.String(150))
    quiz_description = db.Column(db.String(500))
    question_set = db.Column(Serializer)  # Use Serializer for question_set column
    total_marks = db.Column(db.Integer)
