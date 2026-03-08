from engines.bot_engine import BotEngine
from domain.response import Response


class DummyBotEngine(BotEngine):

    def __init__(self, student_service):
        self.student_service = student_service

    def generate_response(self, message):
        content = message.content.lower().strip()

        # ==============================
        # 1️⃣ Select All Students
        # ==============================
        if "all students" in content or "select all students" in content:
            students = self.student_service.get_all_students()

            if not students:
                return Response("No students found.", message.sender)

            # 👈 Return raw data instead of string
            return Response(students, message.sender)

        # ==============================
        # 2️⃣ Students Above 3.7
        # ==============================
        elif "above 3.7" in content:
            students = self.student_service.get_students_above_gpa(3.7)

            if not students:
                return Response("No students above 3.7 GPA.", message.sender)

            return Response(students, message.sender)

        # ==============================
        # 3️⃣ Students Above 3.3
        # ==============================
        elif "above 3.3" in content:
            students = self.student_service.get_students_above_gpa(3.3)

            if not students:
                return Response("No students above 3.3 GPA.", message.sender)

            return Response(students, message.sender)

        # ==============================
        # 4️⃣ Greeting Handling
        # ==============================
        elif "hello" in content or "hi" in content:
            return Response("Hello 👋 How can I help you?", message.sender)

        # ==============================
        # 5️⃣ Help Command
        # ==============================
        elif "help" in content:
            return Response(
                "Try:\n"
                "- select all students\n"
                "- students above 3.7\n"
                "- students above 3.3",
                message.sender
            )

        # ==============================
        # 6️⃣ Unknown Command
        # ==============================
        return Response(
            "I am not inteleligent enough to understand that",
            message.sender
        )