from flask import Blueprint, render_template, request, flash, jsonify  # Import necessary modules
from flask_login import login_required, current_user  # Import login-related functions
from . import db  # Import database instance
import json  # Import json module

views = Blueprint('views', __name__)  # Create views Blueprint

@views.route('/', methods=['GET', 'POST'])
@login_required
def home():
    return render_template("home.html", user=current_user)  # Render the home template with the current user
