from flask import Flask, request, jsonify
import time

app = Flask(__name__)

users = {
    "admin": {
        "password": "securepassword",
        "failed_attempts": 0,
        "locked_until": 0
    }
}

MAX_ATTEMPTS = 5
LOCK_TIME = 60

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if username not in users:
        return jsonify({"message": "Invalid credentials"}), 401

    user = users[username]
    current_time = time.time()

    if current_time < user["locked_until"]:
        return jsonify({"message": "Account locked. Try again later."}), 403

    if password == user["password"]:
        user["failed_attempts"] = 0
        return jsonify({"message": "Login successful"}), 200
    else:
        user["failed_attempts"] += 1

        if user["failed_attempts"] >= MAX_ATTEMPTS:
            user["locked_until"] = current_time + LOCK_TIME
            user["failed_attempts"] = 0
            return jsonify({"message": "Too many attempts. Account locked."}), 403

        return jsonify({"message": "Invalid credentials"}), 401

if __name__ == "__main__":
    app.run(debug=True)
