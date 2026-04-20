from flask import Flask, request, jsonify
from .service import add_student, get_students, get_student
from exceptions import StudentNotFoundException

app = Flask(__name__)

# 🔹 Home route (IMPORTANT - fixes "Not Found")
@app.route("/")
def home():
    return jsonify({
        "message": "Student Service Running",
        "routes": {
            "GET all": "/students",
            "GET one": "/students/<id>",
            "POST": "/students"
        }
    })


# 🔹 Add student
@app.route("/students", methods=["POST"])
def create_student():
    try:
        data = request.json

        if not data or "id" not in data or "name" not in data:
            return jsonify({"error": "Invalid input"}), 400

        student = add_student(data["id"], data["name"])
        return jsonify(student), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# 🔹 Get all students
@app.route("/students", methods=["GET"])
def students():
    return jsonify(get_students())


# 🔹 Get single student
@app.route("/students/<int:student_id>", methods=["GET"])
def student(student_id):
    try:
        return jsonify(get_student(student_id))

    except StudentNotFoundException as e:
        return jsonify({"error": str(e)}), 404


if __name__ == "__main__":
    app.run(port=5000, debug=True)