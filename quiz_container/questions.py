import json  # Import necessary module
from sqlalchemy import TypeDecorator, Text  # Import specific modules

class Serializer(TypeDecorator):
    impl = Text

    def process_bind_param(self, value, dialect):
        # Convert Python object to JSON string for storage
        return json.dumps(value.__dict__)

    def process_result_value(self, value, dialect):
        # Convert JSON string to QuestionSet object on retrieval
        data = json.loads(value)
        return QuestionSet(questions=[Question(**question) for question in data['questions']])

class Question:
    def __init__(self, question_text="", answer_choices=None, correct_answer="", marks=1):
        # Initialize Question attributes
        self.question_text = question_text
        self.answer_choices = answer_choices or []
        self.correct_answer = correct_answer
        self.marks = marks

class QuestionSet:
    def __init__(self, quiz_title="", quiz_description="", questions=None):
        # Initialize QuestionSet attributes
        self.quiz_title = quiz_title
        self.quiz_description = quiz_description
        self.total_marks = 0
        
        # Convert questions to list of dictionaries
        if questions != None:
            self.questions = [question.__dict__ for question in questions]
            self.total_marks = sum(question.marks for question in questions)

    def addQuestion(self, question):
        # Add a question and update total marks
        self.questions.append(question.__dict__)
        self.total_marks += question.marks
