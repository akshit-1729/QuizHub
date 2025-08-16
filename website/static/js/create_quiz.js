// addQuestion function is called when a new question is added to the quiz form.
let questionCounter = 0;

function addQuestion() {
    // Increment the question counter.
    questionCounter++;

    // Get the question container element from the HTML.
    const questionContainer = document.querySelector('.question-container');

    // Create a new div element for the question.
    const newQuestionDiv = document.createElement('div');
    newQuestionDiv.classList.add('form-group', 'question-card');
    newQuestionDiv.id = `questionCard${questionCounter}`;
    newQuestionDiv.setAttribute('data-questionid', questionCounter);

    // Populate the new question div with HTML content.
    newQuestionDiv.innerHTML = `
        <label for="${questionCounter}question">Question ${questionCounter}</label>
        <input type="text" class="form-control" id="${questionCounter}question" name="${questionCounter}question" placeholder="Enter question" required>
        <div class="row mt-2">
            <!-- Options A, B, C, D input fields -->
            <div class="col">
                <label for="${questionCounter}optionA">A</label>
                <input type="text" class="form-control" id="${questionCounter}optionA" name="${questionCounter}optionA" placeholder="Option A" required>
            </div>
            <div class="col">
                <label for="${questionCounter}optionB">B</label>
                <input type="text" class="form-control" id="${questionCounter}optionB" name="${questionCounter}optionB" placeholder="Option B" required>
            </div>
            <div class="col">
                <label for="${questionCounter}optionC">C</label>
                <input type="text" class="form-control" id="${questionCounter}optionC" name="${questionCounter}optionC" placeholder="Option C" required>
            </div>
            <div class="col">
                <label for="${questionCounter}optionD">D</label>
                <input type="text" class="form-control" id="${questionCounter}optionD" name="${questionCounter}optionD" placeholder="Option D" required>
            </div>
            
            <!-- Correct Option dropdown -->
            <div class="col">
                <label for="correctOption${questionCounter}">Correct Option</label>
                <select class="form-control" id="correctOption${questionCounter}" required>
                    <option value="A">A</option>
                    <option value="B">B</option>
                    <option value="C">C</option>
                    <option value="D">D</option>
                </select>
            </div>
            
            <!-- Remove question button -->
            <div class="col">
                <div class="remove-question" onclick="removeQuestion('questionCard${questionCounter}')">
                    🗑️ Remove
                </div>
            </div>
        </div>
    `;

    // Append the new question div to the question container.
    questionContainer.appendChild(newQuestionDiv);
}

// removeQuestion function is called to remove a question from the quiz form.
function removeQuestion(questionId) {
    // Get the question element to remove.
    const questionToRemove = document.getElementById(questionId);

    // Remove the question element from the DOM.
    questionToRemove.remove();

    // Update question labels for the remaining questions.
    for (let i = 1; i <= questionCounter; i++) {
        const questionCard = document.getElementById(`questionCard${i}`);
        if (questionCard == null) continue;
        const questionLabel = questionCard.querySelector('label');
        questionLabel.textContent = `Question ${i}`;
    }
}

// navigateToCreateQuiz function is called when the user wants to navigate to the Quiz Listing Page.
function navigateToCreateQuiz() {
    alert('Navigate to Quiz Listing Page');
}

// removeNumbersAtStart function extracts numeric values from the start of the input string.
function removeNumbersAtStart(inputString) {
    const regex = /^\d+/;
    const param = inputString.replace(regex, '');
    const id = (inputString.match(regex) || [])[0];
    return { id, param };
}

// Event listener for the quiz form submission.
document.getElementById('quizForm').addEventListener('submit', function (event) {

    // Create a FormData object from the form.
    const formData = new FormData(event.target);

    // Create an object to store quiz data.
    const quizData = {};

    // Iterate over form data and organize it into the quizData object.
    formData.forEach((value, key) => {
        // Extract numeric ID and parameter from the form field name.
        const { id, param } = removeNumbersAtStart(key);

        // Organize data based on ID and parameter.
        if (id === undefined) {
            quizData[param] = value;
        } else {
            if (!quizData[id]) {
                quizData[id] = {};
                quizData[id]['CorrectAnswer'] = document.getElementById(`correctOption${id}`).value;
            }
            quizData[id][param] = value;
        }
    });

    // Make a POST request to submit the quiz data to the server.
    fetch('/submit_quiz', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(quizData),
    })
    .then(response => {
        if (response.ok){
            window.location.href = '/'
        }
    })
});
