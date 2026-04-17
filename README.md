cat > README.md <<'EOF'
# 🔐 SecureVault  
### File Encryption & Access Control System

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Backend-Flask-black?style=for-the-badge&logo=flask)
![Security](https://img.shields.io/badge/Security-AES--256-green?style=for-the-badge)

---

## 🚀 Overview

SecureVault is a secure file management system that encrypts files using AES-256 and enforces role-based access control.

---

## 🔐 Features

- AES-256 File Encryption
- Secure Key Management
- Role-Based Access Control
- Admin Dashboard (analytics only)
- User Dashboard (upload/download/delete)
- Encrypted File Preview
- Clean modern UI

---

## 👥 Roles

### 👤 User
- Upload files
- Download decrypted files
- View encrypted data
- Delete files

### 🛡️ Admin
- View total users
- View total files
- Monitor usage (NO file access)

---

## ⚙️ Tech Stack

- Python
- Flask
- SQLite
- Cryptography (Fernet)
- HTML/CSS

---

## 📂 Project Structure

secure_file_app/
│
├── app.py                  # Main Flask application entry point
├── config.py               # App configuration (paths, secrets, DB)
├── models.py               # Database models (User, EncryptedFile, ActivityLog)
├── extensions.py           # Flask extensions (db, login manager)
├── requirements.txt        # Dependencies
├── README.md               # Project documentation
├── .gitignore              # Ignore unnecessary files
│
├── blueprints/             # Modular route handlers
│   ├── __init__.py
│   ├── auth.py             # Login, Register, Logout
│   ├── files.py            # Upload, Encrypt, Download, Delete
│   └── admin.py            # Admin dashboard & analytics
│
├── encryption/             # Encryption logic
│   ├── __init__.py
│   └── crypto.py           # AES (Fernet) encryption/decryption
│
├── templates/              # HTML (Jinja2 templates)
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── files.html
│   ├── upload.html
│   ├── view_encrypted.html
│   └── admin_dashboard.html
│
├── static/                 # Frontend assets
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
│
├── uploads/                # (Ignored) Decrypted temp files
├── encrypted/              # (Ignored) Encrypted files
└── keys/                   # (Ignored) Encryption keys

---

## ▶️ Run Locally

```bash
git clone https://github.com/rohanramgopal/securevault.git
cd securevault

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
python app.py

💡 Why This Project Stands Out
Real-world security implementation
Full-stack system design
Role-based architecture
Production-style structure
👨‍💻 Author

Rohan Ramgopal
