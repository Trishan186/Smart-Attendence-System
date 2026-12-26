import subprocess
from flask import Flask, render_template, request
import csv

app = Flask(__name__)


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Register Student
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        roll = request.form["roll"]
        department = request.form["department"]
        semester = request.form["semester"]

        with open("database/students.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, roll, department, semester])

        return """
        <h2>✅ Student Registered Successfully!</h2>
        <br>
        <a href="/">Back to Home</a>
        """

    return render_template("register.html")


# View Students
@app.route("/students")
def students():

    student_list = []

    with open("database/students.csv", "r") as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            student_list.append(row)

    return render_template("students.html", students=student_list)


# Take Attendance
@app.route("/take_attendance")
def take_attendance():

    subprocess.run(["python", "recognize_faces.py"])

    return """
    <h2>✅ Attendance Completed Successfully!</h2>
    <br>
    <a href="/">Back to Home</a>
    """


# View Attendance
@app.route("/attendance")
def attendance():

    attendance_list = []

    with open("attendance.csv", "r") as file:
        reader = csv.reader(file)

        next(reader)

        for row in reader:
            attendance_list.append(row)

    return render_template("attendance.html", attendance=attendance_list)


# Run Flask
if __name__ == "__main__":
    app.run(debug=True)

# Practicing Git commits for Gsoc 2027