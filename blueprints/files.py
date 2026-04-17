import os
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, send_file
from flask_login import login_required, current_user
from werkzeug.utils import secure_filename

from extensions import db
from models import EncryptedFile, ActivityLog
from encryption.crypto import generate_file_key, encrypt_bytes, decrypt_bytes

files_bp = Blueprint("files", __name__, url_prefix="/files")


def log_activity(action, details=None, file_id=None):
    entry = ActivityLog(
        action=action,
        details=details,
        user_id=current_user.id if current_user.is_authenticated else None,
        file_id=file_id,
    )
    db.session.add(entry)
    db.session.commit()


def user_only():
    return current_user.role == "user"


@files_bp.route("/dashboard")
@login_required
def dashboard():
    if current_user.role == "admin":
        return redirect(url_for("admin.dashboard"))

    files = (
        EncryptedFile.query
        .filter_by(user_id=current_user.id)
        .order_by(EncryptedFile.created_at.desc())
        .limit(10)
        .all()
    )
    file_count = EncryptedFile.query.filter_by(user_id=current_user.id).count()

    return render_template(
        "dashboard.html",
        files=files,
        file_count=file_count,
    )


@files_bp.route("/upload", methods=["GET", "POST"])
@login_required
def upload_file():
    if not user_only():
        flash("Only users can upload files.", "danger")
        return redirect(url_for("admin.dashboard"))

    if request.method == "POST":
        uploaded_file = request.files.get("file")

        if not uploaded_file or uploaded_file.filename == "":
            flash("Please choose a file.", "warning")
            return redirect(url_for("files.upload_file"))

        original_filename = secure_filename(uploaded_file.filename)
        file_data = uploaded_file.read()

        if not file_data:
            flash("File is empty.", "warning")
            return redirect(url_for("files.upload_file"))

        file_key = generate_file_key()
        encrypted_data = encrypt_bytes(file_data, file_key)

        unique_id = uuid.uuid4().hex
        stored_filename = f"{unique_id}_{original_filename}"
        encrypted_filename = f"{stored_filename}.enc"
        encrypted_key_filename = f"{unique_id}.key"

        encrypted_path = os.path.join(current_app.config["ENCRYPTED_FOLDER"], encrypted_filename)
        key_path = os.path.join(current_app.config["KEY_FOLDER"], encrypted_key_filename)

        os.makedirs(current_app.config["ENCRYPTED_FOLDER"], exist_ok=True)
        os.makedirs(current_app.config["KEY_FOLDER"], exist_ok=True)

        with open(encrypted_path, "wb") as ef:
            ef.write(encrypted_data)

        with open(key_path, "wb") as kf:
            kf.write(file_key)

        new_file = EncryptedFile(
            original_filename=original_filename,
            stored_filename=stored_filename,
            encrypted_filename=encrypted_filename,
            encrypted_key_filename=encrypted_key_filename,
            user_id=current_user.id,
        )
        db.session.add(new_file)
        db.session.commit()

        log_activity("upload", f"Uploaded {original_filename}", new_file.id)
        flash("File encrypted and uploaded successfully.", "success")
        return redirect(url_for("files.list_files"))

    return render_template("upload.html")


@files_bp.route("/list")
@login_required
def list_files():
    if current_user.role == "admin":
        return redirect(url_for("admin.dashboard"))

    files = (
        EncryptedFile.query
        .filter_by(user_id=current_user.id)
        .order_by(EncryptedFile.created_at.desc())
        .all()
    )

    return render_template("files.html", files=files)


@files_bp.route("/download/<int:file_id>")
@login_required
def download_file(file_id):
    if current_user.role != "user":
        flash("Only users can download files.", "danger")
        return redirect(url_for("admin.dashboard"))

    file_record = EncryptedFile.query.get_or_404(file_id)

    if file_record.user_id != current_user.id:
        flash("You are not authorized to download this file.", "danger")
        return redirect(url_for("files.list_files"))

    encrypted_path = os.path.join(current_app.config["ENCRYPTED_FOLDER"], file_record.encrypted_filename)
    key_path = os.path.join(current_app.config["KEY_FOLDER"], file_record.encrypted_key_filename)

    if not os.path.exists(encrypted_path) or not os.path.exists(key_path):
        flash("Encrypted file or key missing.", "danger")
        return redirect(url_for("files.list_files"))

    with open(encrypted_path, "rb") as ef:
        encrypted_data = ef.read()

    with open(key_path, "rb") as kf:
        file_key = kf.read()

    decrypted_data = decrypt_bytes(encrypted_data, file_key)

    output_path = os.path.join(current_app.config["UPLOAD_FOLDER"], file_record.original_filename)
    with open(output_path, "wb") as out:
        out.write(decrypted_data)

    log_activity("download", f"Downloaded {file_record.original_filename}", file_record.id)
    return send_file(output_path, as_attachment=True, download_name=file_record.original_filename)


@files_bp.route("/download-encrypted/<int:file_id>")
@login_required
def download_encrypted_file(file_id):
    if current_user.role != "user":
        flash("Only users can download encrypted files.", "danger")
        return redirect(url_for("admin.dashboard"))

    file_record = EncryptedFile.query.get_or_404(file_id)

    if file_record.user_id != current_user.id:
        flash("You are not authorized to download this encrypted file.", "danger")
        return redirect(url_for("files.list_files"))

    encrypted_path = os.path.join(current_app.config["ENCRYPTED_FOLDER"], file_record.encrypted_filename)

    if not os.path.exists(encrypted_path):
        flash("Encrypted file not found.", "danger")
        return redirect(url_for("files.list_files"))

    return send_file(encrypted_path, as_attachment=True, download_name=file_record.encrypted_filename)


@files_bp.route("/view-encrypted/<int:file_id>")
@login_required
def view_encrypted_file(file_id):
    if current_user.role != "user":
        flash("Only users can view encrypted files.", "danger")
        return redirect(url_for("admin.dashboard"))

    file_record = EncryptedFile.query.get_or_404(file_id)

    if file_record.user_id != current_user.id:
        flash("You are not authorized to view this encrypted file.", "danger")
        return redirect(url_for("files.list_files"))

    encrypted_path = os.path.join(current_app.config["ENCRYPTED_FOLDER"], file_record.encrypted_filename)

    if not os.path.exists(encrypted_path):
        flash("Encrypted file not found.", "danger")
        return redirect(url_for("files.list_files"))

    with open(encrypted_path, "rb") as ef:
        encrypted_data = ef.read()

    encrypted_preview = encrypted_data[:3000].decode("utf-8", errors="replace")

    return render_template(
        "view_encrypted.html",
        file=file_record,
        encrypted_preview=encrypted_preview
    )


@files_bp.route("/delete/<int:file_id>")
@login_required
def delete_file(file_id):
    if current_user.role != "user":
        flash("Only users can delete files.", "danger")
        return redirect(url_for("admin.dashboard"))

    file_record = EncryptedFile.query.get_or_404(file_id)

    if file_record.user_id != current_user.id:
        flash("You are not authorized to delete this file.", "danger")
        return redirect(url_for("files.list_files"))

    encrypted_path = os.path.join(current_app.config["ENCRYPTED_FOLDER"], file_record.encrypted_filename)
    key_path = os.path.join(current_app.config["KEY_FOLDER"], file_record.encrypted_key_filename)

    if os.path.exists(encrypted_path):
        os.remove(encrypted_path)

    if os.path.exists(key_path):
        os.remove(key_path)

    db.session.delete(file_record)
    db.session.commit()

    flash("File deleted successfully.", "success")
    return redirect(url_for("files.list_files"))
