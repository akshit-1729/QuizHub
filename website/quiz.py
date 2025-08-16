from quiz_container.questions import Question, QuestionSet  # Import Question and QuestionSet classes
from flask import Blueprint, render_template, request, flash, jsonify, Flask, redirect, url_for  # Import necessary modules
from flask_login import login_required, current_user  # Import login-related functions
from .models import Quiz  # Import Quiz model
from . import db  # Import database instance
import json  # Import json module
import time  # Import time module

quiz = Blueprint('quiz', __name__)  # Create quiz Blueprint

@quiz.route('/submit_quiz', methods=['GET', 'POST'])
@quiz.route('/create_quiz', methods=['GET', 'POST'])
@login_required
def create_quiz():
    if request.method == 'POST':
        data = request.get_json()
        print(data)

        questions_list = []

        # Process each question in the received data
        for key, value in data.items():

            if isinstance(value, str):
                continue

            # Create a Question instance for each question
            single_question = Question()
            for question_details, question_value in value.items():
                if question_details == 'question':
                    single_question.question_text = question_value
                elif question_details == 'CorrectAnswer':
                    single_question.correct_answer = question_value
                else:
                    single_question.answer_choices.append(question_value)

            questions_list.append(single_question)

        quiz_title = data['quizTitle']
        quiz_description = data['quizDescription']
        all_question_set = QuestionSet(quiz_title, quiz_description, questions_list)

        # Create a new Quiz instance and add it to the database
        new_quiz = Quiz(user_id=current_user.id, quiz_name=quiz_title, quiz_description=quiz_description, question_set=all_question_set, total_marks=all_question_set.total_marks)

        db.session.add(new_quiz)
        db.session.commit()

        flash('Quiz Added Successfully!', category='success')

        return redirect(url_for('views.home'))

    return render_template("create_quiz.html", user=current_user)

@quiz.route('/quiz_list', methods=['GET', 'POST'])
@login_required
def quiz_list():
    # Retrieve all quizzes from the database
    quizes = Quiz.query.all()
    # Create a list of dictionaries containing quiz information
    all_quizes = [{'id': quiz.id, 'name': quiz.quiz_name, 'description': quiz.quiz_description} for quiz in quizes]
    all_quizes.sort(key=lambda x: x['id'])
    return render_template("quiz_list.html", user=current_user, all_quizes=all_quizes)

@quiz.route('/take_quiz', methods=['POST'])
@login_required
def take_quiz():
    data = request.get_json()
    quizID = data["quizID"]
    
    # Retrieve the selected quiz from the database
    quiz_row = Quiz.query.filter_by(id=quizID).first()
    return jsonify({"redirect": redirect(url_for('quiz.display_quiz'))})

@quiz.route('/display_quiz/<int:quiz_id>', methods=['GET', 'POST'])
@login_required
def display_quiz(quiz_id):
    # Retrieve the selected quiz from the database
    quiz_row = Quiz.query.filter_by(id=quiz_id).first()
    return render_template("display_quiz.html", user=current_user, quiz=quiz_row)


@quiz.route('/evaluate_quiz',  methods=['GET', 'POST'])
@login_required
def evaluate_quiz():

    data = request.get_json()
    quiz_id = data.get('quizID')
    selected_answers = data.get('selectedAnswers')
    quiz_row = Quiz.query.filter_by(id=quiz_id).first()

    user_marks = 0
    total_marks = 0

    for questionid, question in enumerate(quiz_row.question_set.questions):
        total_marks += 1
        questionid_str = str(questionid + 1)
        if questionid_str in selected_answers and question['correct_answer'] == selected_answers[questionid_str]:
            user_marks += 1

    response_data = {
            'status': 'success',
            'message': 'Answers submitted successfully',
            'user_marks': user_marks,
            'total_marks': total_marks
        }

    return jsonify(response_data)


