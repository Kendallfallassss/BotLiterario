const chat = document.getElementById("chat");
const input = document.getElementById("question");

function addMessage(text, className) {
    const div = document.createElement("div");
    div.className = className;
    div.textContent = text;
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
}

function sendQuestion() {
    const question = input.value.trim();
    if (!question) return;

    addMessage("Tú: " + question, "user-message");
    input.value = "";

    fetch(`http://localhost:8090/ask?q=${encodeURIComponent(question)}`)
        .then(res => res.json())
        .then(data => {
            addMessage("Bot: " + data.answer, "bot-message");
        })
        .catch(() => {
            addMessage("Bot: Error al conectar con el servidor.", "bot-message");
        });
}

function handleKey(event) {
    if (event.key === "Enter") {
        sendQuestion();
    }
}
