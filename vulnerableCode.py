"""
WARNING:
This file intentionally contains vulnerable code.
DO NOT use in production.
For security testing / demo purposes only.
"""

import os
import pickle
import hashlib
import random
import sqlite3
from flask import Flask, request

app = Flask(__name__)

# ============================================================
# 1. HARDCODED CREDENTIALS
# ============================================================

DB_USERNAME = "admin"
DB_PASSWORD = "SuperSecret123"
API_KEY = "sk_live_1234567890abcdef"
SECRET_KEY = "hardcoded_flask_secret"

app.config["SECRET_KEY"] = SECRET_KEY


# ============================================================
# 2. SQL INJECTION
# ============================================================

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # ❌ Vulnerable: string concatenation
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)

    result = cursor.fetchone()
    conn.close()

    if result:
        return "Login successful"
    return "Invalid credentials"


# ============================================================
# 3. COMMAND INJECTION
# ============================================================

@app.route("/ping")
def ping():
    ip = request.args.get("ip")
    # ❌ Vulnerable to command injection
    os.system(f"ping -c 1 {ip}")
    return "Ping executed"


# ============================================================
# 4. INSECURE DESERIALIZATION
# ============================================================

@app.route("/load", methods=["POST"])
def load_data():
    data = request.files["file"].read()
    # ❌ Dangerous: arbitrary code execution possible
    obj = pickle.loads(data)
    return str(obj)


# ============================================================
# 5. WEAK HASHING (MD5)
# ============================================================

def hash_password(password):
    # ❌ MD5 is broken and insecure
    return hashlib.md5(password.encode()).hexdigest()


# ============================================================
# 6. INSECURE RANDOM FOR TOKEN
# ============================================================

def generate_token():
    # ❌ Not cryptographically secure
    return str(random.random())


# ============================================================
# 7. PATH TRAVERSAL
# ============================================================

@app.route("/read")
def read_file():
    filename = request.args.get("file")
    # ❌ No validation
    with open(f"files/{filename}", "r") as f:
        return f.read()


# ============================================================
# 8. EVAL INJECTION
# ============================================================

@app.route("/calculate")
def calculate():
    expression = request.args.get("expr")
    # ❌ Arbitrary code execution
    result = eval(expression)
    return str(result)


# ============================================================
# 9. DEBUG MODE ENABLED
# ============================================================

if __name__ == "__main__":
    # ❌ Debug mode exposes stack traces
    app.run(debug=True)
