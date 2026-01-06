# Brute Force Detection System

A defensive cybersecurity project that demonstrates how brute-force login attacks are detected and mitigated using account lockout mechanisms.

This system simulates a login endpoint, tracks failed authentication attempts, and temporarily locks accounts after repeated failures.

---

## 🚀 Features
- Login simulation via API
- Failed login attempt tracking
- Automatic account lockout after multiple failures
- Time-based account unlock
- Simple and lightweight implementation

---

## 🧠 Cybersecurity Concepts Covered
- Brute-force attacks
- Authentication security
- Rate limiting
- Account lockout policies
- Defensive security mechanisms

---

## 🛠️ Technologies Used
- Python
- Flask

---

## 📁 Project Structure
bruteforce-detection-system/
├── app.py
├── requirements.txt
└── README.md

yaml
Copy code

---

## ▶️ How to Run
Install dependencies:
```bash
pip install flask
Start the server:

bash
Copy code
python app.py
The application runs on:

cpp
Copy code
http://127.0.0.1:5000
🧪 Testing the Login Endpoint
Example request using curl:

bash
Copy code
curl -X POST http://127.0.0.1:5000/login \
-H "Content-Type: application/json" \
-d '{"username":"admin","password":"wrong"}'
