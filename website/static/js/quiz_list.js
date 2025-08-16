

function sendQuizDataToFlask(selectedQuiz) {

    window.location.href = '/display_quiz/' + selectedQuiz

    // console.log(selectedQuiz)
    // data = {
    //     "quizID": selectedQuiz
    // }
    // fetch('/take_quiz', {
    //     method: 'POST',
    //     headers: {
    //         'Content-Type': 'application/json',
    //     },
    //     body: JSON.stringify(data),
    // })
    // .then(response => response.json())
    // .then(data => {
    //     if (data.redirect) {
    //         console.log("redirect")
    //         window.location.href = data.redirect;
    //     } else {
    //         console.log('Unexpected response:', data);
    //     }
    // })
    // .catch(error => {
    //     console.error('Error:', error);
    // });


}

