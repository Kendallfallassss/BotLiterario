from flask import Flask, request, jsonify
from cargar import load_documents
from rag import ask_question
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)

@app.route("/load", methods=["GET"])
def load():
    result = load_documents()
    return jsonify(result)

@app.route("/ask", methods=["GET"])
def ask():
    question = request.args.get("q")

    if not question:
        return jsonify({"error": "Debe enviar una pregunta"}), 400

    answer = ask_question(question)
    return jsonify({
        "question": question,
        "answer": answer
    })

if __name__ == "__main__":
    app.run(port=8090)
