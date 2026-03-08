from hashlib import sha256


class PasswordHasher:

    @staticmethod
    def hash_password(password: str) -> str:
        return sha256(password.encode()).hexdigest()

    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        return sha256(password.encode()).hexdigest() == hashed