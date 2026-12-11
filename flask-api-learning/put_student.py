from flask import Flask, jsonify, request

app = Flask(__name__)

students=[{"id":1, "name": "kathiravan", "department": "CSE"},
        {"id":2, "name": "kumar", "department": "IT"},
        {"id":3, "name": "hello", "department": "cse"},
        {"id":4, "name": "welcome", "department": "IT"}
    ]

@app.route("/students/<int:student_id>", method=["PUT"])
def update_student(student_id):
    data = request.get_json()

    if not data:
        return jsonify({"error":"json body required"})

    for student in students:
        if student["id"] == student_id:
            name = data.get("name")
            department = data.get("department")

            if not name or not department:
                return jsonify({"error":"name and department requried"}), 400

            student["name"] = name
            student["department"] = department

            return jsonify({
                "message": "stedent successfully updated",
                "student": student
            }), 200

    return jsonify({"error":"student not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)