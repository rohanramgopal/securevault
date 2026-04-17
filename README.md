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
├── blueprints/
├── encryption/
├── templates/
├── static/
├── app.py
├── models.py
├── config.py
├── requirements.txt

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
