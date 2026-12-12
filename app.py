
import tkinter as tk
from tkinter import ttk, messagebox

from database.database import DatabaseManager
from modules.student import Student


class StudentManagementApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1000x650")
        self.root.configure(bg="#f0f2f5")

        self.db = DatabaseManager()
        self.selected_id = None

        self.create_widgets()
        self.load_students()

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="STUDENT MANAGEMENT SYSTEM",
            font=("Arial", 22, "bold"),
            bg="#243447",
            fg="white",
            pady=15
        )
        title.pack(fill="x")

        form = tk.LabelFrame(
            self.root,
            text="Student Details",
            font=("Arial", 12, "bold"),
            padx=15,
            pady=15
        )
        form.pack(fill="x", padx=20, pady=15)

        self.entries = {}

        fields = [
            "Roll Number", "Name", "Age",
            "Course", "Email", "Phone"
        ]

        for i, field in enumerate(fields):
            row = i // 2
            col = (i % 2) * 2

            tk.Label(
                form,
                text=field + ":",
                font=("Arial", 11)
            ).grid(row=row, column=col, padx=10, pady=8, sticky="w")

            entry = tk.Entry(form, width=30, font=("Arial", 11))
            entry.grid(row=row, column=col + 1, padx=10, pady=8)

            self.entries[field] = entry

        buttons = tk.Frame(self.root, bg="#f0f2f5")
        buttons.pack(pady=10)

        tk.Button(
            buttons, text="Add Student",
            command=self.add_student, width=15,
            bg="#198754", fg="white"
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            buttons, text="Update Student",
            command=self.update_student, width=15,
            bg="#0d6efd", fg="white"
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            buttons, text="Delete Student",
            command=self.delete_student, width=15,
            bg="#dc3545", fg="white"
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            buttons, text="Clear",
            command=self.clear_fields, width=15
        ).grid(row=0, column=3, padx=5)

        search_frame = tk.Frame(self.root, bg="#f0f2f5")
        search_frame.pack(pady=10)

        tk.Label(
            search_frame, text="Search:",
            font=("Arial", 11), bg="#f0f2f5"
        ).pack(side="left", padx=5)

        self.search_entry = tk.Entry(search_frame, width=35)
        self.search_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame, text="Search",
            command=self.search_students
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame, text="Show All",
            command=self.load_students
        ).pack(side="left", padx=5)

        table_frame = tk.Frame(self.root)
        table_frame.pack(fill="both", expand=True, padx=20, pady=15)

        columns = (
            "ID", "Roll No", "Name",
            "Age", "Course", "Email", "Phone"
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120)

        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.select_student)

    def get_student_data(self):
        return Student(
            self.entries["Roll Number"].get().strip(),
            self.entries["Name"].get().strip(),
            self.entries["Age"].get().strip(),
            self.entries["Course"].get().strip(),
            self.entries["Email"].get().strip(),
            self.entries["Phone"].get().strip()
        )

    def validate_student(self, student):
        valid, message = student.validate()

        if not valid:
            messagebox.showerror("Validation Error", message)
            return False

        return True

    def add_student(self):
        student = self.get_student_data()

        if not self.validate_student(student):
            return

        try:
            self.db.add_student(student)
            messagebox.showinfo("Success", "Student added successfully!")
            self.clear_fields()
            self.load_students()

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def load_students(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for student in self.db.get_all_students():
            self.tree.insert("", "end", values=student)

    def search_students(self):
        keyword = self.search_entry.get().strip()

        for item in self.tree.get_children():
            self.tree.delete(item)

        for student in self.db.search_students(keyword):
            self.tree.insert("", "end", values=student)

    def select_student(self, event):
        selected = self.tree.selection()

        if not selected:
            return

        values = self.tree.item(selected[0], "values")
        self.selected_id = values[0]

        fields = [
            "Roll Number", "Name", "Age",
            "Course", "Email", "Phone"
        ]

        for i, field in enumerate(fields):
            self.entries[field].delete(0, tk.END)
            self.entries[field].insert(0, values[i + 1])

    def update_student(self):
        if self.selected_id is None:
            messagebox.showwarning(
                "Select Student",
                "Please select a student from the table."
            )
            return

        student = self.get_student_data()

        if not self.validate_student(student):
            return

        try:
            self.db.update_student(self.selected_id, student)
            messagebox.showinfo("Success", "Student updated successfully!")
            self.clear_fields()
            self.load_students()

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def delete_student(self):
        if self.selected_id is None:
            messagebox.showwarning(
                "Select Student",
                "Please select a student to delete."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this student?"
        )

        if confirm:
            self.db.delete_student(self.selected_id)
            messagebox.showinfo("Success", "Student deleted successfully!")
            self.clear_fields()
            self.load_students()

    def clear_fields(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.selected_id = None
        self.tree.selection_remove(self.tree.selection())


def run_app():
    root = tk.Tk()
    app = StudentManagementApp(root)
    root.mainloop()
