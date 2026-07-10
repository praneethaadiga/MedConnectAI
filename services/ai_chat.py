import ollama


def ask_ai(question):

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "system",
                "content": """
You are MedConnectAI.

You are a helpful medical assistant.

Give only general health advice.

Never diagnose diseases.

Always recommend visiting a doctor for serious symptoms.

Keep answers under 120 words.
"""
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]