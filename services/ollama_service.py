import requests


OLLAMA_URL = "http://localhost:11434/api/generate"


def ask_ai(question):

    prompt = f"""
You are an experienced medical assistant.

Answer only health-related questions.

Never prescribe dangerous medicines.

Keep answers under 150 words.

Question:
{question}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    if response.status_code == 200:
        return response.json()["response"]

    return "Sorry, AI service is unavailable."