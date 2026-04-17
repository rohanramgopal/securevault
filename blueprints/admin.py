from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from sqlalchemy import func
from extensions import db
from models import User, EncryptedFile

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/dashboard")
@login_required
def dashboard():
    if current_user.role != "admin":
        flash("Admin access only.", "danger")
        return redirect(url_for("files.dashboard"))

    total_users = User.query.count()
    total_files = EncryptedFile.query.count()

    files_per_user = (
        db.session.query(
            User.username,
            User.email,
            func.count(EncryptedFile.id).label("file_count")
        )
        .outerjoin(EncryptedFile, User.id == EncryptedFile.user_id)
        .group_by(User.id, User.username, User.email)
        .order_by(func.count(EncryptedFile.id).desc(), User.username.asc())
        .all()
    )

    return render_template(
        "admin_dashboard.html",
        total_users=total_users,
        total_files=total_files,
        files_per_user=files_per_user
    )
