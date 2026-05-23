import json
import os

USER_FILE = "data/users.json"

def load_users():
    if not os.path.exists(USER_FILE):
        return {}
    with open(USER_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f, indent=2)

def register_user(username, password, role="user"):
    users = load_users()
    if username in users:
        return False
    users[username] = {
        "password": password,
        "role": role,
        "history": []
    }
    save_users(users)
    return True

def authenticate_user(username, password):
    users = load_users()
    if username in users and users[username]["password"] == password:
        return users[username]["role"]
    return None

def add_history(username, record):
    users = load_users()
    if username in users:
        users[username]["history"].append(record)
        save_users(users)

def get_all_patients():
    users = load_users()
    return {u:v for u,v in users.items() if v["role"] == "user"}
