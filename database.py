import mysql.connector

class Database:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",  
            database="student_db"
        )
        self.cursor = self.connection.cursor()

    def test_connection(self):
        return "Connected to MySQL successfully!"

    def add_student(self, name, age, grade):
        query = "INSERT INTO students (name, age, grade) VALUES (%s, %s, %s)"
        values = (name, age, grade)
        self.cursor.execute(query, values)
        self.connection.commit()

    def get_students(self):
        self.cursor.execute("SELECT * FROM students")
        return self.cursor.fetchall()
    def update_student(self, student_id, name, age, grade):
        query = """
            UPDATE students
            SET name = %s, age = %s, grade = %s
            WHERE id = %s
        """
        values = (name, age, grade, student_id)
        self.cursor.execute(query, values)
        self.connection.commit()