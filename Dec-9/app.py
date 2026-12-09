from flask import Flask, render_template, request, redirect, url_for
from database import get_connection
from datetime import date

app = Flask(__name__)


# 1. Display all students

@app.route("/")
def home():

    con = get_connection()
    cursor = con.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()
    con.close()

    return render_template(
        "index.html",
        students=students
    )


# 2. Add student

@app.route("/add-student", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        name = request.form["name"].strip()
        class_name = request.form["class_name"].strip()

        if not name or not class_name:
            return "Name and class are required", 400

        con = get_connection()
        cursor = con.cursor()

        cursor.execute("""
            INSERT INTO students(name, class_name)
            VALUES (%s, %s)
        """, (name, class_name))

        con.commit()

        cursor.close()
        con.close()

        return redirect(url_for("home"))

    return render_template("add_student.html")


# 3. Mark attendance

@app.route("/attendance", methods=["GET", "POST"])
def mark_attendance():

    con = get_connection()
    cursor = con.cursor(dictionary=True)

    if request.method == "POST":

        attendance_date = request.form["attendance_date"]

        students = cursor.execute(
            "SELECT id FROM students"
        )

        students = cursor.fetchall()

        try:

            for student in students:

                student_id = student["id"]

                status = request.form.get(
                    f"status_{student_id}"
                )

                if status not in ("Present", "Absent"):
                    raise ValueError("Select attendance for every student")

                cursor.execute("""
                    INSERT INTO attendance
                    (student_id, attendance_date, status)
                    VALUES (%s, %s, %s)

                    ON DUPLICATE KEY UPDATE
                    status = VALUES(status)
                """, (
                    student_id,
                    attendance_date,
                    status
                ))

            con.commit()

        except Exception as e:

            con.rollback()
            cursor.close()
            con.close()

            return str(e), 400

        cursor.close()
        con.close()

        return redirect(url_for("report"))

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()
    con.close()

    return render_template(
        "attendance.html",
        students=students,
        today=date.today().isoformat()
    )


# 4. Attendance report

@app.route("/report")
def report():

    con = get_connection()
    cursor = con.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            s.id,
            s.name,
            s.class_name,

            COUNT(a.id) AS total_days,

            COALESCE(
                SUM(
                    CASE
                        WHEN a.status = 'Present'
                        THEN 1 ELSE 0
                    END
                ), 0
            ) AS present_days

        FROM students s

        LEFT JOIN attendance a
        ON s.id = a.student_id

        GROUP BY
            s.id,
            s.name,
            s.class_name

    """)

    students = cursor.fetchall()

    results = []

    for student in students:

        total = student["total_days"]

        present = student["present_days"]

        percentage = (
            (present / total) * 100
            if total > 0 else 0
        )

        results.append({
            "name": student["name"],
            "class_name": student["class_name"],
            "total": total,
            "present": present,
            "percentage": round(percentage, 2),
            "low_attendance": percentage < 75 and total > 0
        })

    cursor.close()
    con.close()

    return render_template(
        "report.html",
        results=results
    )


if __name__ == "__main__":

    app.run(debug=True)
