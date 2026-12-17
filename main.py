
from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3

app = FastAPI(
    title="Employee Management API",
    description="Database-backed Employee Management Service",
    version="1.0.0"
)

def get_connection():
    return sqlite3.connect("employee.db")

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        task TEXT NOT NULL,
        status TEXT DEFAULT 'Pending'
    )
    """)

    conn.commit()
    conn.close()

create_table()

class Employee(BaseModel):
    name: str
    task: str

class StatusUpdate(BaseModel):
    status: str

@app.get("/")
def home():
    return {"message": "Employee API Running Successfully"}

@app.post("/employees")
def add_employee(employee: Employee):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO employees (name, task) VALUES (?, ?)",
        (employee.name, employee.task)
    )

    conn.commit()
    employee_id = cursor.lastrowid
    conn.close()

    return {
        "message": "Employee added successfully",
        "employee_id": employee_id
    }

@app.get("/employees")
def view_employees():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()
    conn.close()

    return {"employees": employees}

@app.put("/employees/{employee_id}")
def update_status(employee_id: int, update: StatusUpdate):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE employees SET status = ? WHERE id = ?",
        (update.status, employee_id)
    )

    updated = cursor.rowcount
    conn.commit()
    conn.close()

    if updated:
        return {"message": "Status updated successfully"}

    return {"message": "Employee not found"}

@app.get("/employees/count")
def count_employees():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM employees")
    total = cursor.fetchone()[0]
    conn.close()

    return {"total_employees": total}
