import streamlit as st


class RegisterPage:

    def __init__(self, auth_service):
        self.auth_service = auth_service

    def render(self):
        st.title("📝 Register")

        username = st.text_input("New Username")
        password = st.text_input("New Password", type="password")

        if st.button("Register"):

            
            if not username.strip():
                st.error("Username cannot be empty.")
            
            elif not password.strip():
                st.error("Password cannot be empty.")
            
            else:
                success, message = self.auth_service.register(
                    username.strip(),
                    password.strip()
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)

        if st.button("Back to Login"):
            st.session_state["page"] = "login"
            st.rerun()