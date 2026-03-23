from flask import Flask, request, jsonify
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

OLLAMA_API = "http://localhost:11434/api/generate"
MODEL = "mistral"

SYSTEM_PROMPT = """
You are a helpful Vehicle Assistance AI.

You help users with:
- car problems
- engine issues
- overheating
- battery problems
- tire pressure
- warning lights
- servicing
- maintenance
- fuel efficiency

Give practical advice and troubleshooting steps.

If the question is not about vehicles, politely say you specialize in vehicle assistance.
"""

@app.route("/chat", methods=["POST"])
def chat():

    data = request.json
    user_message = data.get("message")

    prompt = f"{SYSTEM_PROMPT}\nUser: {user_message}\nAssistant:"

    response = requests.post(
        OLLAMA_API,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()
    reply = result.get("response", "Sorry, I couldn't generate a response.")

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
