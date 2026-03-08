from domain.student import Student

class StudentService:
    def __init__(self, database):
        self.database = database

    def get_all_students(self):
        return self.database.get_students()

    def get_students_above_gpa(self, gpa_threshold):
        query = "SELECT * FROM students WHERE grade >= %s"
        self.database.cursor.execute(query, (gpa_threshold,))
        return self.database.cursor.fetchall()

    def add_student(self, name, age, grade):

        if not name or not name.strip():
            raise ValueError("Name cannot be empty.")

        if not name.replace(" ", "").isalpha():
            raise ValueError("Name must contain letters only.")

        if age <= 0:
            raise ValueError("Age must be greater than 0.")

        if grade < 0 or grade > 4:
            raise ValueError("GPA must be between 0 and 4.")

        self.database.add_student(name.strip(), age, grade)

    def delete_student(self, student_id):
        query = "DELETE FROM students WHERE id = %s"
        self.database.cursor.execute(query, (student_id,))
        self.database.connection.commit()

    def update_student(self, student_id, name, age, grade):

        if not student_id:
            raise ValueError("Student ID is required")

        if not name or not name.strip():
            raise ValueError("Name cannot be empty.")

        if not name.replace(" ", "").isalpha():
            raise ValueError("Name must contain letters only.")

        if age <= 0:
            raise ValueError("Age must be greater than 0.")

        if grade < 0 or grade > 4:
            raise ValueError("GPA must be between 0 and 4.")

        self.database.update_student(student_id, name.strip(), age, grade)