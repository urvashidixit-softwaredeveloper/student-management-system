
import sqlite3
import os


class DatabaseManager:

    def __init__(self):
        self.db_path = os.path.join(
            os.path.dirname(__file__),
            "students.db"
        )
        self.create_table()

    def connect(self):
        return sqlite3.connect(self.db_path)

    def create_table(self):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                roll_no TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                age INTEGER,
                course TEXT,
                email TEXT,
                phone TEXT
            )
        """)

        conn.commit()
        conn.close()

    def add_student(self, student):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO students
            (roll_no, name, age, course, email, phone)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            student.roll_no,
            student.name,
            student.age,
            student.course,
            student.email,
            student.phone
        ))

        conn.commit()
        conn.close()

    def get_all_students(self):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()

        conn.close()
        return students

    def search_students(self, keyword):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM students
            WHERE roll_no LIKE ?
            OR name LIKE ?
            OR course LIKE ?
        """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"))

        students = cursor.fetchall()
        conn.close()
        return students

    def update_student(self, student_id, student):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE students
            SET roll_no=?, name=?, age=?, course=?, email=?, phone=?
            WHERE id=?
        """, (
            student.roll_no,
            student.name,
            student.age,
            student.course,
            student.email,
            student.phone,
            student_id
        ))

        conn.commit()
        conn.close()

    def delete_student(self, student_id):
        conn = self.connect()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM students WHERE id=?",
            (student_id,)
        )

        conn.commit()
        conn.close()
