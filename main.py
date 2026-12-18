
from fastapi import FastAPI, HTTPException
import sqlite3

from database import create_table
from models import (
    add_student,
    get_students,
    get_student,
    update_student,
    delete_student
)
from schemas import Student

app = FastAPI(title="Student Management API")

create_table()

@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}

@app.post("/students")
def create_student(student: Student):
    try:
        student_id = add_student(
            student.name,
            student.age,
            student.course,
            student.email
        )

        return {
            "message": "Student added successfully",
            "student_id": student_id
        }

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

@app.get("/students")
def read_students():
    return get_students()

@app.get("/students/{student_id}")
def read_student(student_id: int):
    student = get_student(student_id)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student

@app.put("/students/{student_id}")
def edit_student(student_id: int, student: Student):
    try:
        updated = update_student(
            student_id,
            student.name,
            student.age,
            student.course,
            student.email
        )

        if not updated:
            raise HTTPException(status_code=404, detail="Student not found")

        return {"message": "Student updated successfully"}

    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Email already exists")

@app.delete("/students/{student_id}")
def remove_student(student_id: int):
    deleted = delete_student(student_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted successfully"}