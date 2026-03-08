from utils.password_hasher import PasswordHasher


class AuthService:

    def __init__(self, user_repository, admin_repository):
        self.user_repository = user_repository
        self.admin_repository = admin_repository

    def register(self, username: str, password: str):
        if self.user_repository.find_user(username):
            return False, "User already exists"

        password_hash = PasswordHasher.hash_password(password)

        self.user_repository.add_user(
            username,
            password_hash,
            role="USER"
        )

        return True, "Registration successful"

    def login(self, username: str, password: str):

        # 1️⃣ Check Admin First
        admin = self.admin_repository.get_admin()

        if username == admin["username"]:
            if PasswordHasher.verify_password(password, admin["password"]):
                return True, "ADMIN"
            else:
                return False, "Invalid password"

        # 2️⃣ Check Normal Users
        user = self.user_repository.find_user(username)

        if not user:
            return False, "User not found"

        if not PasswordHasher.verify_password(password, user["password"]):
            return False, "Invalid password"

        return True, user["role"]