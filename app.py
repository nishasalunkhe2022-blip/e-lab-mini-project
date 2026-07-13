from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def create_database():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        roll TEXT,
        name TEXT,
        branch TEXT,
        year TEXT
    )
    """)

    conn.commit()
    conn.close()

create_database()

USERNAME = "admin"
PASSWORD = "1234"

@app.route("/", methods=["GET", "POST"])
def login():

    error = ""

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == USERNAME and password == PASSWORD:
            return redirect(url_for("dashboard"))
        else:
            error = "Invalid Username or Password"

    return render_template("login.html", error=error)

@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM students")
    total_students = cur.fetchone()[0]

    conn.close()

    return render_template(
        "dashboard.html",
        total_students=total_students
    )

@app.route("/students", methods=["GET", "POST"])
def students():

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    if request.method == "POST":

        roll = request.form["roll"]
        name = request.form["name"]
        branch = request.form["branch"]
        year = request.form["year"]

        cur.execute("""
        INSERT INTO students
        (roll,name,branch,year)
        VALUES(?,?,?,?)
        """, (roll, name, branch, year))

        conn.commit()

    cur.execute("SELECT * FROM students")
    student_list = cur.fetchall()

    conn.close()

    return render_template(
        "students.html",
        students=student_list
    )

@app.route("/logout")
def logout():
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)