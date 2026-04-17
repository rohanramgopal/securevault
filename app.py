import os
from flask import Flask, render_template
from config import Config
from extensions import db, login_manager
from models import User
from encryption.crypto import generate_rsa_key_pair
from blueprints.auth import auth_bp
from blueprints.files import files_bp
from blueprints.admin import admin_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "warning"

    app.register_blueprint(auth_bp)
    app.register_blueprint(files_bp)
    app.register_blueprint(admin_bp)

    with app.app_context():
        os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
        os.makedirs(app.config["ENCRYPTED_FOLDER"], exist_ok=True)
        os.makedirs(app.config["KEY_FOLDER"], exist_ok=True)

        db.create_all()
        ensure_rsa_keys(app)
        ensure_default_admin()

    @app.errorhandler(404)
    def page_not_found(error):
        return render_template("404.html"), 404

    return app


def ensure_rsa_keys(app):
    if not os.path.exists(app.config["RSA_PRIVATE_KEY_PATH"]) or not os.path.exists(app.config["RSA_PUBLIC_KEY_PATH"]):
        generate_rsa_key_pair(
            private_path=app.config["RSA_PRIVATE_KEY_PATH"],
            public_path=app.config["RSA_PUBLIC_KEY_PATH"],
        )


def ensure_default_admin():
    from config import Config

    existing = User.query.filter_by(email=Config.ADMIN_EMAIL).first()
    if not existing:
        admin = User(
            username=Config.ADMIN_USERNAME,
            email=Config.ADMIN_EMAIL,
            role="admin",
        )
        admin.set_password(Config.ADMIN_PASSWORD)
        db.session.add(admin)
        db.session.commit()


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
