from flask import Flask, jsonify, request

app = Flask(__name__)

students=[{"id":1, "name": "kathiravan", "department": "CSE"},
        {"id":2, "name": "kumar", "department": "IT"},
        {"id":3, "name": "hello", "department": "cse"},
        {"id":4, "name": "welcome", "department": "IT"}
    ]

@app.route("/students", methods = ["GET"])
def get_students():
    return jsonify(students)

if __name__ == "__main__":
    app.run(debug=True)