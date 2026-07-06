from flask import Flask, render_template, request, jsonify
from ai_engine import generate_response
import csv
from datetime import datetime
from pathlib import Path

app = Flask(__name__)
FEEDBACK_FILE = Path("feedback.csv")

def init_feedback_file():
    if not FEEDBACK_FILE.exists():
        with FEEDBACK_FILE.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["timestamp", "function", "user_input", "response", "helpful"])

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    function_name = data.get("function", "").strip()
    user_input = data.get("user_input", "").strip()
    prompt_style = data.get("prompt_style", "beginner").strip()

    if not function_name or not user_input:
        return jsonify({"error": "Please select a function and enter your input."}), 400

    try:
        response = generate_response(function_name, user_input, prompt_style)
        return jsonify({"response": response})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/feedback", methods=["POST"])
def feedback():
    data = request.get_json()
    init_feedback_file()

    with FEEDBACK_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.now().isoformat(timespec="seconds"),
            data.get("function", ""),
            data.get("user_input", ""),
            data.get("response", ""),
            data.get("helpful", "")
        ])

    return jsonify({"message": "Feedback saved successfully."})

if __name__ == "__main__":
    init_feedback_file()
    app.run(debug=True)
