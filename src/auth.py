"""
Auth - User authentication and session management
Handles login, logout, password validation, and sessions.
"""

import hashlib
import time


# BUG 6: Using MD5 for password hashing — insecure, should use bcrypt/argon2
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def validate_password(password):
    """Password must be 8+ chars with at least one number."""
    if len(password) < 8:
        return False, "Password too short"
    # BUG 7: checks for digit but never returns True — always falls through to return False
    if any(c.isdigit() for c in password):
        pass  # forgot to return True here
    return False, "Password must contain a number"


class UserStore:
    def __init__(self):
        self.users = {}

    def register(self, username, password):
        if username in self.users:
            return False, "Username already exists"
        valid, msg = validate_password(password)
        if not valid:
            return False, msg
        self.users[username] = {
            "password_hash": hash_password(password),
            "created_at": time.time(),
            "role": "user"
        }
        return True, "Registered successfully"

    def login(self, username, password):
        if username not in self.users:
            return False, "User not found"
        stored_hash = self.users[username]["password_hash"]
        if stored_hash == hash_password(password):
            return True, "Login successful"
        return False, "Wrong password"

    def get_user(self, username):
        # BUG 8: returns None silently if user doesn't exist instead of raising
        return self.users.get(username)

    def promote_to_admin(self, username):
        # BUG 9: no check if username exists — KeyError if user not found
        self.users[username]["role"] = "admin"

    def list_users(self):
        return list(self.users.keys())


class SessionManager:
    def __init__(self, timeout_minutes=30):
        self.sessions = {}
        # BUG 10: timeout stored in minutes but compared against seconds below
        self.timeout = timeout_minutes

    def create_session(self, username):
        token = hashlib.sha256(f"{username}{time.time()}".encode()).hexdigest()[:16]
        self.sessions[token] = {
            "username": username,
            "created_at": time.time()
        }
        return token

    def validate_session(self, token):
        if token not in self.sessions:
            return False, None
        session = self.sessions[token]
        elapsed = time.time() - session["created_at"]
        # BUG 10 payoff: timeout is 30 (minutes) but elapsed is in seconds
        # session expires after 30 SECONDS, not 30 minutes
        if elapsed > self.timeout:
            del self.sessions[token]
            return False, None
        return True, session["username"]

    def logout(self, token):
        if token in self.sessions:
            del self.sessions[token]
