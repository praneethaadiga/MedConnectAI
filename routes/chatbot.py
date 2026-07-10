from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required
import requests

chatbot = Blueprint(
    "chatbot",
    __name__
)

OLLAMA_URL = "http://localhost:11434/api/generate"

MODEL = "llama3"


@chatbot.route("/chatbot")
@login_required
def chatbot_page():

    return render_template("chatbot.html")


@chatbot.route("/chatbot/ask", methods=["POST"])
@login_required
def ask():

    message = request.json.get("message")

    prompt = f"""
You are MedConnectAI.

Answer only medical questions.

If the user describes symptoms,
suggest possible causes,
basic precautions,
and advise consulting a doctor.

Question:
{message}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    answer = response.json()["response"]

    return jsonify({
        "reply": answer
    })