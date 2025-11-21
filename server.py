from flask import Flask, request, jsonify
import json
from flask_cors import CORS

DATA_FILE = "data.json"
app = Flask(__name__)
CORS(app)

def load_students():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_students(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify({"users": load_students()})

@app.route("/students/update", methods=["POST"])
def update_student():
    update = request.json
    data = load_students()
    for aluno in data:
        if aluno["email"] == update["email"]:
            aluno["school_grades"] = update.get("school_grades", aluno.get("school_grades", {}))
            aluno["messages"] = update.get("messages", aluno.get("messages", []))
            break
    save_students(data)
    return jsonify({"status": "success"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

