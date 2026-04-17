import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = "securevault-super-secret-key"
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "app.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
    ENCRYPTED_FOLDER = os.path.join(BASE_DIR, "encrypted")
    KEY_FOLDER = os.path.join(BASE_DIR, "keys")

    RSA_PRIVATE_KEY_PATH = os.path.join(KEY_FOLDER, "server_private.pem")
    RSA_PUBLIC_KEY_PATH = os.path.join(KEY_FOLDER, "server_public.pem")

    ADMIN_USERNAME = "admin"
    ADMIN_EMAIL = "admin@securevault.com"
    ADMIN_PASSWORD = "Admin@123"
