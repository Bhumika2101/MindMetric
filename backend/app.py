from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app)

# MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",       # change if needed
    password="password",   # change if needed
    database="sem_project"
)
cursor = db.cursor(dictionary=True)

@app.route('/saveResult', methods=['POST'])
def save_result():
    data = request.get_json()
    username = data.get("username")
    score = data.get("score")

    if not username or score is None:
        return jsonify({"error": "Missing data"}), 400

    cursor.execute("INSERT INTO results (username, score) VALUES (%s, %s)", (username, score))
    db.commit()

    return jsonify({"message": "Result saved successfully"}), 201

@app.route('/getResults', methods=['GET'])
def get_results():
    cursor.execute("SELECT * FROM results ORDER BY created_at DESC")
    results = cursor.fetchall()
    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True)
