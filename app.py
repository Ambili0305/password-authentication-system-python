import re
import hashlib
import getpass

def is_strong_password(password):
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register():
    while True:
        password = getpass.getpass("Create a strong password: ")
        if is_strong_password(password):
            print("Registration successful!")
            return hash_password(password)
        else:
            print("Weak password! Try again.")

def login(stored_hash):
    attempts = 3
    while attempts > 0:
        password = getpass.getpass("Enter password: ")
        if hash_password(password) == stored_hash:
            print("Login successful!")
            return
        else:
            attempts -= 1
            print(f"Incorrect password! Attempts left: {attempts}")
    print("Account locked.")

if __name__ == "__main__":
    print("===== User Registration =====")
    stored_hash = register()
    print("\n===== User Login =====")
    login(stored_hash)
