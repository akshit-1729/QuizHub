from flask import Blueprint, render_template, request, flash, redirect, url_for  # Import necessary modules
from .models import Users  # Import Users model
from werkzeug.security import generate_password_hash, check_password_hash  # Import password-related functions
from . import db  # Import database instance
from flask_login import login_user, login_required, logout_user, current_user  # Import login-related functions

auth = Blueprint('auth', __name__)  # Create auth Blueprint

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = Users.query.filter_by(email=email).first()  # Query the database for the user
        if user:
            if check_password_hash(user.password, password):  # Check if the password is correct
                flash('Logged in successfully!', category='success')
                login_user(user, remember=True)  # Log in the user
                return redirect(url_for('views.home'))
            else:
                flash('Incorrect password, try again.', category='error')
        else:
            flash('Email does not exist.', category='error')

    return render_template("login.html", user=current_user)  # Render the login template

@auth.route('/logout')
@login_required
def logout():
    logout_user()  # Log out the current user
    return redirect(url_for('auth.login'))  # Redirect to the login page

@auth.route('/sign-up', methods=['GET', 'POST'])
def sign_up():
    if request.method == 'POST':
        email = request.form.get('email')
        first_name = request.form.get('firstName')
        password1 = request.form.get('password1')
        password2 = request.form.get('password2')

        user = Users.query.filter_by(email=email).first()  # Check if the email already exists
        if user:
            flash('Email already exists.', category='error')
        elif len(email) < 4:
            flash('Email must be greater than 3 characters.', category='error')
        elif len(first_name) < 2:
            flash('First name must be greater than 1 character.', category='error')
        elif password1 != password2:
            flash('Passwords don\'t match.', category='error')
        elif len(password1) < 7:
            flash('Password must be at least 7 characters.', category='error')
        else:
            # Create a new user and add to the database
            new_user = Users(email=email, first_name=first_name, password=generate_password_hash(password1))
            db.session.add(new_user)
            db.session.commit()
            login_user(new_user, remember=True)  # Log in the new user
            flash('Account created!', category='success')
            return redirect(url_for('views.home'))

    return render_template("sign_up.html", user=current_user)  # Render the sign-up template
