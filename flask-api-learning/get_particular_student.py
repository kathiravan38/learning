from flask import Flask, jsonify, request

app = Flask(__name__)

students={
        1: {"id":1, "name": "kathiravan", "department": "CSE"},
        2: {"id":2, "name": "kumar", "department": "IT"},
        3: {"id":3, "name": "hello", "department": "cse"},
        4: {"id":4, "name": "welcome", "department": "IT"}
    }

@app.route("/students/<int:student_id>", methods = ["GET"])
def get_student_parameter(student_id):
    result = students.get(student_id)
    if result is None:
        return jsonify({"error": "student not found"}), 404
    return jsonify(result), 200

if __name__ == "__main__":
    app.run(debug=True)