from flask import Flask, jsonify, request

app = Flask(__name__)

students=[{"id":1, "name": "kathiravan", "department": "CSE"},
        {"id":2, "name": "kumar", "department": "IT"},
        {"id":3, "name": "hello", "department": "cse"},
        {"id":4, "name": "welcome", "department": "IT"}
    ]

@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    if not data:
        return jsonify({"error":"json body required"}), 400
    name = data.get("name")
    department = data.get("department")

    if not name or not department:
        return jsonify({"error": "name or department is required"}), 400
    
    new_student = {"id":max([s["id"] for s in students], default=0)+1,
                    "name": name,
                    "department": department
                }

    students.append(new_student)

    return jsonify({
        "message": "student added successfully",
        "student": new_student
    }), 201

if __name__ == "__main__":
    app.run(debug=True)