from flask import Flask, render_template, request
import csv

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    response = ""

    if request.method == "POST":

        roll_no = request.form["roll_no"]
        pin = request.form["pin"]
        question = request.form["question"]

        verified = False
        student_name = ""

        with open("students.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if row["roll_no"] == roll_no and row["parent_pin"] == pin:
                    verified = True
                    student_name = row["name"]
                    break

        if not verified:
            response = "Verification Failed"

        else:

            if question == "attendance":

                with open("attendance.csv", "r") as file:
                    reader = csv.DictReader(file)

                    for row in reader:
                        if row["roll_no"] == roll_no:
                            response = f"""
Student: {student_name}

Attendance: {row['attendance']}%
"""
                            break

            elif question == "marks":

                result = []

                with open("marks.csv", "r") as file:
                    reader = csv.DictReader(file)

                    for row in reader:
                        if row["roll_no"] == roll_no:
                            result.append(
                                f"{row['subject']} : {row['marks']}"
                            )

                response = f"""
Student: {student_name}

<br><br>

""" + "<br>".join(result)

            elif question == "notices":

                notices = []

                with open("notices.csv", "r") as file:
                    reader = csv.DictReader(file)

                    for row in reader:
                        notices.append(row["notice"])

                response = f"""
Student: {student_name}

<br><br>

""" + "<br>".join(notices)

            elif question == "profile":

                with open("students.csv", "r") as file:
                    reader = csv.DictReader(file)

                    for row in reader:
                        if row["roll_no"] == roll_no:

                            response = f"""
Student Name: {row['name']}

<br><br>

Branch: {row['branch']}

<br>

Year: {row['year']}

<br>

Parent Name: {row['parent_name']}

<br>

Contact: {row['contact']}
"""
                            break

    return render_template(
        "index.html",
        response=response
    )


@app.route("/student/<roll_no>")
def get_student(roll_no):

    with open("students.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["roll_no"] == roll_no:
                return row

    return {"message": "Student not found"}


@app.route("/marks/<roll_no>")
def get_marks(roll_no):

    marks = []

    with open("marks.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["roll_no"] == roll_no:
                marks.append(row)

    return marks


@app.route("/attendance/<roll_no>")
def get_attendance(roll_no):

    with open("attendance.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["roll_no"] == roll_no:
                return row

    return {"message": "Attendance not found"}


@app.route("/verify/<roll_no>/<pin>")
def verify_student(roll_no, pin):

    with open("students.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["roll_no"] == roll_no and row["parent_pin"] == pin:
                return {
                    "status": "verified",
                    "name": row["name"]
                }

    return {
        "status": "failed"
    }


@app.route("/student-summary/<roll_no>")
def student_summary(roll_no):

    student = None
    attendance = None
    marks = []

    # Student Details
    with open("students.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["roll_no"] == roll_no:
                student = row
                break

    # Attendance
    with open("attendance.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["roll_no"] == roll_no:
                attendance = row["attendance"]
                break

    # Marks
    with open("marks.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["roll_no"] == roll_no:
                marks.append({
                    "subject": row["subject"],
                    "marks": row["marks"]
                })

    if student is None:
        return {"message": "Student not found"}

    return {
        "name": student["name"],
        "branch": student["branch"],
        "attendance": attendance,
        "marks": marks
    }


@app.route("/ask/<roll_no>/<pin>/<question>")
def ask_bot(roll_no, pin, question):

    verified = False
    student_name = ""

    with open("students.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["roll_no"] == roll_no and row["parent_pin"] == pin:
                verified = True
                student_name = row["name"]
                break

    if not verified:
        return {"message": "Verification Failed"}

    if question.lower() == "attendance":

        with open("attendance.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if row["roll_no"] == roll_no:
                    return {
                        "response": f"{student_name} attendance is {row['attendance']}%"
                    }

    elif question.lower() == "marks":

        result = []

        with open("marks.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                if row["roll_no"] == roll_no:
                    result.append(
                        f"{row['subject']} : {row['marks']}"
                    )

        return {
            "response": result
        }

    return {
        "response": "Question not supported"
    }


if __name__ == "__main__":
    app.run(debug=True)