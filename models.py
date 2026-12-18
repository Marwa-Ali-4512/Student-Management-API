
from database import get_connection


def add_student(name, age, course, email):
    conn = get_connection()

    try:
        cursor = conn.execute(
            "INSERT INTO students (name, age, course, email) VALUES (?, ?, ?, ?)",
            (name, age, course, email)
        )

        conn.commit()
        return cursor.lastrowid

    finally:
        conn.close()


def get_students():
    conn = get_connection()

    try:
        students = conn.execute(
            "SELECT * FROM students"
        ).fetchall()

        return [dict(student) for student in students]

    finally:
        conn.close()


def get_student(student_id):
    conn = get_connection()

    try:
        student = conn.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        return dict(student) if student else None

    finally:
        conn.close()


def update_student(student_id, name, age, course, email):
    conn = get_connection()

    try:
        cursor = conn.execute(
            """UPDATE students
               SET name = ?, age = ?, course = ?, email = ?
               WHERE id = ?""",
            (name, age, course, email, student_id)
        )

        conn.commit()
        return cursor.rowcount > 0

    finally:
        conn.close()


def delete_student(student_id):
    conn = get_connection()

    try:
        cursor = conn.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        conn.commit()
        return cursor.rowcount > 0

    finally:
        conn.close()
