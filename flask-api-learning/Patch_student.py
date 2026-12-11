from flask import Flask, jsonify, request

app = Flask(__name__)

students=[{"id":1, "name": "kathiravan", "department": "CSE"},
        {"id":2, "name": "kumar", "department": "IT"},
        {"id":3, "name": "hello", "department": "cse"},
        {"id":4, "name": "welcome", "department": "IT"}
    ]

@app.route("/students/<int:student_id",method=["PATCH"])
def patch_student(student_id):
    data = request.get_json()

    if not isinstance(data, dict) or not data:
        return jsonify({"error":"valid json body required"}), 400

    for student in students:
        if student["id"] == student_id:
            if "name" in data:
                student["name"] = data["name"]

            if "department" in data:
                student["department"] = data["department"]

            return jsonify({
            "message":"student is partially updated",
            "student":student
            }), 200

    return jsonify({"error": "studnet is not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)