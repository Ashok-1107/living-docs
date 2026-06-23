"""
Core authentication module.
This is the actual application logic that the BDD tests drive.
"""

import re
import hashlib
import secrets


class AuthError(Exception):
    pass


class AuthSystem:
    def __init__(self):
        self.users = {}
        self.tokens = set()

    def _hash(self, password: str) -> str:
        return hashlib.sha256(password.encode()).hexdigest()

    def _valid_email(self, email: str) -> bool:
        return bool(re.match(r"^[^@]+@[^@]+\.[^@]+$", email))

    def register(self, email: str, password: str) -> dict:
        if not self._valid_email(email):
            raise AuthError("Invalid email format")
        if len(password) < 6:
            raise AuthError("Password too short")
        if email in self.users:
            raise AuthError("Email already registered")
        self.users[email] = self._hash(password)
        return {"success": True, "email": email}

    def login(self, email: str, password: str) -> dict:
        if email not in self.users:
            raise AuthError("User not found")
        if self.users[email] != self._hash(password):
            raise AuthError("Invalid credentials")
        token = secrets.token_hex(16)
        self.tokens.add(token)
        return {"success": True, "token": token}

    def logout(self, token: str) -> dict:
        self.tokens.discard(token)
        return {"success": True}

    def is_token_valid(self, token: str) -> bool:
        return token in self.tokens

    def change_password(self, email: str, current_password: str, new_password: str) -> dict:
        if email not in self.users:
            raise AuthError("User not found")
        if self.users[email] != self._hash(current_password):
            raise AuthError("Current password incorrect")
        if current_password == new_password:
            raise AuthError("New password must differ from current")
        self.users[email] = self._hash(new_password)
        return {"success": True}
