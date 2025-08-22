from flask import Flask, render_template, request, session, jsonify
import requests
import random
import json

app = Flask(__name__)
app.secret_key = "supersecretkey"

OPENROUTER_API_KEY = "API-key"

POSITIONS = ["Product Manager", "Data Analyst"]
QUESTIONS = {
    "Product Manager": [
        "How would you prioritize features for a new product?",
        "Describe a situation where you resolved a conflict in your team.",
        "How do you measure the success of a product?",
        "Describe your approach to market research.",
        "Explain a product decision you made using data."
    ],
    "Data Analyst": [
        "How do you handle missing data?",
        "Explain a time you cleaned messy data.",
        "Describe how you would explain complex data to a non-technical audience.",
        "What metrics would you track for a marketing campaign?",
        "How do you ensure the accuracy of your analysis?"
    ]
}

def get_feedback(question, answer):
    url = "https://api.openrouter.ai/v1/completions"
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }
    prompt = f"""
Question: {question}
Answer: {answer}
Please return a JSON object with:
{{"score": <int 0-10>, "tips": ["tip1","tip2","tip3"]}}
"""
    data = {
        "model": "gpt-4",
        "prompt": prompt,
        "max_tokens": 200
    }
    try:
        response = requests.post(url, headers=headers, json=data, timeout=15)
        if response.status_code == 200:
            text = response.json()["choices"][0]["text"].strip()
            feedback_json = json.loads(text)
            return feedback_json
    except Exception as e:
        print("Error calling API:", e)
    # fallback
    return {"score": 7, "tips": ["Be concise","Focus on impact","Provide examples"]}

@app.route("/")
def index():
    return render_template("spa.html", positions=POSITIONS)

@app.route("/start", methods=["POST"])
def start():
    data = request.json
    position = data.get("position")
    num_questions = int(data.get("num_questions",5))
    selected_questions = random.sample(QUESTIONS[position], num_questions)
    session["position"] = position
    session["questions"] = selected_questions
    session["current"] = 0
    return jsonify({"questions": selected_questions})

@app.route("/answer", methods=["POST"])
def answer():
    data = request.json
    question = data.get("question")
    user_answer = data.get("answer")
    feedback = get_feedback(question, user_answer)
    session["current"] += 1
    done = session["current"] >= len(session.get("questions",[]))
    return jsonify({"feedback": feedback, "done": done})

if __name__ == "__main__":
    app.run(debug=True)
