
function submitQuiz() {
    const answers = {
        q1: "A",
        q2: "A",
        q3: "B",
        q4: "B",
        q5: "B",
        q6: "A",
        q7: "B",
        q8: "B"
    };

    let score = 0;
    let total = Object.keys(answers).length;

    for (let q in answers) {
        const selected = document.querySelector(`input[name="${q}"]:checked`);
        if (selected && selected.value === answers[q]) {
            score++;
        }
    }

    // Hide quiz and show result
    document.getElementById("quiz-container").style.display = "none";
    document.getElementById("result-container").style.display = "block";

    // Display score
    document.getElementById("score").textContent = `Your score: ${score} / ${total}`;
}

