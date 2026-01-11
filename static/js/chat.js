function askQuestion() {
    const questionInput = document.getElementById("question");
    const answerBox = document.getElementById("answer");

    const question = questionInput.value.trim();

    if (!question) {
        answerBox.innerText = "Please enter a question.";
        return;
    }

    // Show loading message
    answerBox.innerText = "Thinking...";

    fetch("/ask", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ question: question })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error("Server error");
        }
        return response.json();
    })
    .then(data => {
        
        answerBox.innerText = data.answer || "No answer found.";
    })
    .catch(error => {
        console.error(error);
        answerBox.innerText = "Error getting response.";
    });
}
