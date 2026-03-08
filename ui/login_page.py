import streamlit as st


class LoginPage:

    def __init__(self, auth_service):
        self.auth_service = auth_service

    def render(self):
        st.title("🔐 Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            success, result = self.auth_service.login(username, password)

            if success:
                st.session_state["authenticated"] = True
                st.session_state["username"] = username
                st.session_state["role"] = result
                st.success("Login successful!")
                st.rerun()
            else:
                st.error(result)

        if st.button("Go to Register"):
            st.session_state["page"] = "register"
            st.rerun()