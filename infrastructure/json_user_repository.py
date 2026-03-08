import json
import os


class JSONUserRepository:

    def __init__(self, file_path="users.json"):
        self.file_path = file_path

        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as f:
                json.dump({}, f)

    def load_users(self):
        with open(self.file_path, "r") as f:
            return json.load(f)

    def save_users(self, users):
        with open(self.file_path, "w") as f:
            json.dump(users, f, indent=4)

    def find_user(self, username):
        users = self.load_users()
        return users.get(username)

    def add_user(self, username, password_hash, role="USER"):
        users = self.load_users()
        users[username] = {
            "password": password_hash,
            "role": role
        }
        self.save_users(users)