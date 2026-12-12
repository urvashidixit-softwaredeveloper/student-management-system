
class Student:

    def __init__(self, roll_no, name, age, course, email, phone):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.course = course
        self.email = email
        self.phone = phone

    def validate(self):
        if not self.roll_no:
            return False, "Roll Number is required"

        if not self.name:
            return False, "Student Name is required"

        if self.age and not self.age.isdigit():
            return False, "Age must be a number"

        return True, "Valid student details"
