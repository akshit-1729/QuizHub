// EvaluateMarks function is triggered when the user submits their quiz answers.
function EvaluateMarks() {
    // Get the quiz ID from the hidden input field in the HTML.
    var quizID = document.getElementById('quizID').value;

    // Get all radio buttons with the name "answer" (assuming it's a unique name for each question).
    var radioButtons = document.querySelectorAll('input[name^="answer"]:checked');

    // Create an object to store quiz ID and selected answers.
    var selectedAnswers = {};
    radioButtons.forEach(function (radioButton) {
        // Extract the question index from the radio button name.
        var questionIndex = radioButton.name.replace('answer', '');
        selectedAnswers[questionIndex] = radioButton.value;
    });

    // Create a data object with quiz ID and selected answers.
    var quizData = {
        quizID: quizID,
        selectedAnswers: selectedAnswers
    };

    // Log the quizData object to the console for debugging purposes.
    console.log(quizData);

    // Make a POST request to the server to evaluate the quiz.
    fetch('/evaluate_quiz', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(quizData),
    })
    .then(response => response.json())
    .then(data => {
        // Log the success response from the server.
        console.log('Success:', data);
        // Update the displayed marks in the HTML using the updateMarks function.
        updateMarks(data.user_marks, data.total_marks);
    })
    .catch(error => {
        // Log any errors that occur during the fetch operation.
        console.error('Error:', error);
    });
}

// updateMarks function updates the displayed marks in the HTML.
function updateMarks(userMarks, totalMarks) {
    // Update the value of the 'marks' input field with the user's marks and total marks.
    document.getElementById('marks').value = `${userMarks} / ${totalMarks}`;
}
