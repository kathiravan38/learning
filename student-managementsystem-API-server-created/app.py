from flask import Flask, jsonify, request

#student data
students = [
    {"id":1, "name": "aadhi", "department": "CSE", "age": 20, "email":"aahi20@gmail.com"},
    {"id":2, "name": "arun", "department": "IT", "age": 19, "email":"arun123@gmail.com"},
    {"id":3, "name": "ashwin", "department": "ECE", "age": 21, "email":"ashwin12@gmail.com"},
    {"id":4, "name": "bala", "department": "IT", "age": 20, "email":"bala25@gmail.com"},
]

app = Flask(__name__)


#home page
@app.route("/")
def home():
    return jsonify({"message":"WELCOME TO STUDENT MANAGEMENT API", "status":"success"})



#display all student
@app.route("/students", methods=["GET"])
def get_all_students():
    return jsonify(students), 200

#display single student
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return jsonify(student), 200

    return jsonify({"error":"studnet not found"}), 404


#create student
@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    if not data:
        return jsonify({"error":"JSON body is required"}), 400
    
    name = data.get("name")
    department = data.get("department")
    age = data.get("age")
    email = data.get("email")

    if not name or not department or not age or not email:
        return jsonify({"error":"all element is required in JSON body"}), 400

    new_student = {"id":max([s["id"] for s in students], default=0)+1,
                    "name":name,
                    "department": department,
                    "age":age,
                    "email":email
                }
    students.append(new_student)

    return jsonify({
        "message": "student successfully created",
        "student": new_student
    }), 201


#update the student using PUT method
@app.route("/students/<int:student_id>", methods=["PUT"])
def put_student(student_id):

    data = request.get_json()

    if not data:
        return jsonify({"error":"JSON body is required"}), 400
    
    for student in students:
        if student["id"] == student_id:  
            name = data.get("name")
            department = data.get("department")
            age = data.get("age")
            email = data.get("email")

            if not name or not department or age is None or not email:
                return jsonify({"error":"all element is required in JSON body"}), 400
            
            student["name"]=name
            student["department"]=department
            student["age"]=age
            student["email"]=email

            return jsonify({
                "message":"student successfully upadted",
                "student": student
            }), 200

    return jsonify({"error":"student not found"}), 404


#student updated using PATCH method
@app.route("/students/<int:student_id>", methods=["PATCH"])
def patch_student(student_id):
    data = request.get_json()

    if not isinstance(data,dict) or not data:
        return jsonify({"error":"JSON body is required"}), 400

    for student in students:
        if student["id"] == student_id:

            if "name" in data:
                student["name"] = data["name"]
            if "department" in data:
                student["department"] = data["department"]
            if "age" in data:
                student["age"] =data["age"]
            if "email" in data:
                student["email"]= data["email"]

            return jsonify({
                "message": "student upadated successfully",
                "student": student
            }), 200

    return jsonify({"error":"student not found"}), 404


#delete student
@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):

    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            return jsonify({"message":"student successfully deleted"}), 200

    return jsonify({"error":"student not found"}), 404



if __name__ == "__main__":
    app.run(debug=True)