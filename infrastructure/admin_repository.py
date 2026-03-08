import json


class AdminRepository:

    def __init__(self, file_path="credentials.json"):
        self.file_path = file_path

    def get_admin(self):
        with open(self.file_path, "r") as f:
            data = json.load(f)
            return data.get("admin")