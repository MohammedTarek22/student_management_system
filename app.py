import streamlit as st
import pandas as pd
import time

# ---------------------
# Services
# ---------------------
from services.auth_service import AuthService
from services.student_service import StudentService
from services.chat_service import ChatService

# ---------------------
# Infrastructure
# ---------------------
from infrastructure.json_user_repository import JSONUserRepository
from infrastructure.admin_repository import AdminRepository
from database import Database

# ---------------------
# Domain
# ---------------------
from domain.user import User
from domain.bot import Bot
from domain.chat_history import ChatHistory

# ---------------------
# Engines
# ---------------------
from engines.dummy_bot_engine import DummyBotEngine

# ---------------------
# UI
# ---------------------
from ui.login_page import LoginPage
from ui.register_page import RegisterPage


st.set_page_config(page_title="Student Management System", layout="wide")

# ================= SESSION =================
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False

if "page" not in st.session_state:
    st.session_state["page"] = "login"

if "messages" not in st.session_state:
    st.session_state["messages"] = []

# ================= AUTH =================
user_repo = JSONUserRepository()
admin_repo = AdminRepository()
auth_service = AuthService(user_repo, admin_repo)

# ================= ROUTING =================
if not st.session_state["authenticated"]:

    if st.session_state["page"] == "login":
        LoginPage(auth_service).render()
    elif st.session_state["page"] == "register":
        RegisterPage(auth_service).render()

else:

    try:
        database = Database()
        student_service = StudentService(database)
    except Exception:
        st.error("Database connection failed.")
        st.stop()

    engine = DummyBotEngine(student_service)
    user = User(st.session_state["username"])
    bot = Bot("Assistant")
    history = ChatHistory()
    chat_service = ChatService(user, bot, engine, history)

    # ================= SIDEBAR =================
    st.sidebar.title(f"Welcome {st.session_state['username']}")

    if st.sidebar.button("Logout"):
        st.session_state.clear()
        st.rerun()

    mode = st.sidebar.radio("Choose Mode", ["Chat Mode", "Manage System"])

    # -------- Popular Commands --------
    st.sidebar.header("📌 Popular Commands")

    def handle_sidebar_command(command_text):
        st.session_state.messages.append(
            {"role": "user", "content": command_text}
        )
        response = chat_service.send_message(command_text)
        st.session_state.messages.append(
            {"role": "assistant", "content": response.content}
        )
        st.rerun()

    if st.sidebar.button("Select All Students"):
        handle_sidebar_command("select all students")

    if st.sidebar.button("Students Above 3.7"):
        handle_sidebar_command("above 3.7")

    if st.sidebar.button("Students Above 3.3"):
        handle_sidebar_command("above 3.3")

    # ================= CHAT MODE =================
    if mode == "Chat Mode":

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                if isinstance(message["content"], list):
                    df = pd.DataFrame(
                        message["content"],
                        columns=["ID", "Name", "Age", "GPA"]
                    )
                    st.dataframe(df, use_container_width=True)
                else:
                    st.markdown(message["content"])

        if prompt := st.chat_input("Type your message..."):
            st.session_state.messages.append(
                {"role": "user", "content": prompt}
            )
            response = chat_service.send_message(prompt)
            st.session_state.messages.append(
                {"role": "assistant", "content": response.content}
            )
            st.rerun()

    # ================= ADMIN MODE =================
    elif mode == "Manage System":

        if st.session_state["role"] != "ADMIN":
            st.error("Access Denied. Admins only.")
        else:
            st.header("🛠 Manage Students")

            tab1, tab2, tab3, tab4 = st.tabs(
                ["➕ Add", "✏ Update", "🗑 Delete", "📋 View"]
            )

            # -------- ADD --------
            with tab1:

                name_input = st.text_input("Student Name")
                age_input = st.text_input("Age")
                gpa_input = st.text_input("GPA")

                name_valid = (
                    name_input.strip() != "" and
                    name_input.replace(" ", "").isalpha()
                )

                try:
                    age_value = int(age_input)
                    age_valid = age_value > 0
                except:
                    age_valid = False

                try:
                    gpa_value = float(gpa_input)
                    gpa_valid = 0 <= gpa_value <= 4
                except:
                    gpa_valid = False

                is_valid = name_valid and age_valid and gpa_valid

                if not is_valid:
                    st.warning("Please enter valid data.")

                if st.button("Add Student", disabled=not is_valid):
                    try:
                        student_service.add_student(
                            name_input.strip(),
                            age_value,
                            gpa_value
                        )

                        msg = st.success("Student added successfully!")
                        time.sleep(1)
                        msg.empty()
                        st.rerun()

                    except ValueError as e:
                        st.error(str(e))
                    except Exception:
                        st.error("Failed to add student.")

            # -------- UPDATE --------
            with tab2:

                students = student_service.get_all_students()

                if students:
                    student_ids = [s[0] for s in students]
                    selected_id = st.selectbox(
                        "Select Student ID",
                        student_ids
                    )

                    new_name = st.text_input("New Name")
                    new_age = st.text_input("New Age")
                    new_gpa = st.text_input("New GPA")

                    try:
                        age_val = int(new_age)
                        gpa_val = float(new_gpa)
                        update_valid = (
                            new_name.strip() != "" and
                            new_name.replace(" ", "").isalpha() and
                            age_val > 0 and
                            0 <= gpa_val <= 4
                        )
                    except:
                        update_valid = False

                    if st.button("Update Student", disabled=not update_valid):
                        try:
                            student_service.update_student(
                                selected_id,
                                new_name.strip(),
                                age_val,
                                gpa_val
                            )

                            msg = st.success("Student updated successfully!")
                            time.sleep(1)
                            msg.empty()
                            st.rerun()

                        except ValueError as e:
                            st.error(str(e))
                        except Exception:
                            st.error("Failed to update student.")

            # -------- DELETE --------
            with tab3:

                students = student_service.get_all_students()

                if students:
                    student_ids = [s[0] for s in students]
                    delete_id = st.selectbox(
                        "Select Student ID to Delete",
                        student_ids
                    )

                    if st.button("Delete Student"):
                        try:
                            student_service.delete_student(delete_id)

                            msg = st.success("Student deleted successfully!")
                            time.sleep(1)
                            msg.empty()
                            st.rerun()

                        except Exception:
                            st.error("Failed to delete student.")

            # -------- VIEW --------
            with tab4:

                students = student_service.get_all_students()

                if students:
                    df = pd.DataFrame(
                        students,
                        columns=["ID", "Name", "Age", "GPA"]
                    )
                    st.dataframe(df, use_container_width=True)