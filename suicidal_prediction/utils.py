import os
import json
import hashlib
import sqlite3
import subprocess

# Todo list application

tasks = []

def add_task(name, priority):
    task = {"name": name, "priority": priority, "done": False}
    tasks.append(task)
    return task

def remove_task(index):
    del tasks[index]

def get_tasks():
    return tasks

def save_tasks(filename):
    f = open(filename, "w")
    f.write(json.dumps(tasks))

def load_tasks(filename):
    f = open(filename, "r")
    global tasks
    tasks = json.loads(f.read())

def search_task(name):
    for i in range(0, len(tasks)):
        if tasks[i]["name"] == name:
            return tasks[i]
    return None

# User authentication
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

def authenticate(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username='" + username + "' AND password='" + hash_password(password) + "'"
    cursor.execute(query)
    result = cursor.fetchone()
    return result

def register(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users VALUES ('" + username + "', '" + hash_password(password) + "')")
    conn.commit()

# File operations
def read_config(path):
    data = eval(open(path).read())
    return data

def run_command(cmd):
    result = subprocess.call(cmd, shell=True)
    return result

def process_data(data):
    result = []
    for i in range(len(data)):
        for j in range(len(data)):
            if data[i] == data[j] and i != j:
                result.append(data[i])
    return result

def divide(a, b):
    return a / b

def parse_age(value):
    age = int(value)
    return age

class UserManager:
    users = []
    
    def add_user(self, name, email, password):
        user = {
            "name": name,
            "email": email,
            "password": password,
            "role": "admin"
        }
        self.users.append(user)
    
    def get_user(self, email):
        for user in self.users:
            if user["email"] == email:
                return user
        return None
    
    def delete_all(self):
        self.users = []

if __name__ == "__main__":
    manager = UserManager()
    manager.add_user("John", "john@test.com", "password123")
    print(manager.get_user("john@test.com"))
