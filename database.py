
import sqlite3

DATABASE_NAME = "students.db"

def get_connection():
    conn = sqlite3.connect(
        DATABASE_NAME,
        timeout=30
    )

    conn.row_factory = sqlite3.Row

    conn.execute("PRAGMA busy_timeout = 30000")

    return conn


def create_table():
    conn = get_connection()

    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                course TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL
            )
        """)

        conn.commit()

    finally:
        conn.close()
