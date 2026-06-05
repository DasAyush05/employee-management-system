from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


def get_employees():
    conn = sqlite3.connect("employee.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM employees")

    employees = cursor.fetchall()

    conn.close()

    return employees


def add_employee(name, age, department, salary):
    conn = sqlite3.connect("employee.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO employees
        (name, age, department, salary)
        VALUES (?, ?, ?, ?)
        """,
        (name, age, department, salary)
    )

    conn.commit()
    conn.close()

def delete_employee(emp_id):
    conn = sqlite3.connect("employee.db")

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM employees WHERE emp_id=?",
        (emp_id,)
    )

    conn.commit()
    conn.close()
def get_employee(emp_id):

    conn = sqlite3.connect("employee.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM employees WHERE emp_id=?",
        (emp_id,)
    )

    employee = cursor.fetchone()

    conn.close()

    return employee

def update_employee(emp_id, name, age, department, salary):

    conn = sqlite3.connect("employee.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE employees
        SET name=?, age=?, department=?, salary=?
        WHERE emp_id=?
        """,
        (name, age, department, salary, emp_id)
    )

    conn.commit()
    conn.close()
@app.route("/")
def home():

    search = request.args.get("search", "")

    conn = sqlite3.connect("employee.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM employees
        WHERE name LIKE ? OR department LIKE ?
        """,
        (f"%{search}%", f"%{search}%")
    )

    employees = cursor.fetchall()
    total_employees = len(employees)
    conn.close()
    
    return render_template(
    "index.html",
    employees=employees,
    search=search,
    total_employees=total_employees
    )

@app.route("/add", methods=["GET", "POST"])
def add():

    if request.method == "POST":

        name = request.form["name"]
        age = request.form["age"]
        department = request.form["department"]
        salary = request.form["salary"]

        add_employee(name, age, department, salary)

        return redirect("/")

    return render_template("add_employee.html")

@app.route("/delete/<int:id>")
def delete(id):

    delete_employee(id)

    return redirect("/")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):

    employee = get_employee(id)

    if request.method == "POST":

        update_employee(
            id,
            request.form["name"],
            request.form["age"],
            request.form["department"],
            request.form["salary"]
        )

        return redirect("/")

    return render_template(
        "edit_employee.html",
        employee=employee
    )

if __name__ == "__main__":
    app.run(debug=True)