import os
from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app
from flask_login import login_required, current_user
from app.services.settings_service import SettingsService
from app.services.auth_service import AuthService
from app.extensions import bcrypt
from app.repositories.user_repository import UserRepository
from app.middleware.auth_middleware import admin_required
from werkzeug.utils import secure_filename

settings_bp = Blueprint("settings", __name__, url_prefix="/settings")


@settings_bp.route("/", methods=["GET", "POST"])
@login_required
@admin_required
def system_settings():
    settings = SettingsService.get()
    if request.method == "POST":
        company_name = request.form.get("company_name", "Inventory Pro")
        currency = request.form.get("currency", "USD")
        timezone = request.form.get("timezone", "UTC")
        low_stock_threshold = request.form.get("low_stock_threshold", 10)
        SettingsService.update(company_name, currency, timezone, low_stock_threshold)
        flash("Settings saved.", "success")
        return redirect(url_for("settings.system_settings"))
    return render_template("settings/system_settings.html", settings=settings)


def allowed_file(filename):
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@settings_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    if request.method == "POST":
        data = {}
        username = request.form.get("username")
        email = request.form.get("email")
        if username:
            data["username"] = username
        if email:
            data["email"] = email

        contact_no = request.form.get("contact_no")
        address = request.form.get("address")
        if contact_no is not None:
            data["contact_no"] = contact_no
        if address is not None:
            data["address"] = address

        if current_user.role == "admin":
            full_name = request.form.get("full_name")
            gender = request.form.get("gender")
            if full_name is not None:
                data["full_name"] = full_name
            if gender is not None:
                data["gender"] = gender

        new_password = request.form.get("new_password")
        if new_password:
            data["password"] = bcrypt.generate_password_hash(new_password).decode("utf-8")

        file = request.files.get("profile_img")
        if file and file.filename and allowed_file(file.filename):
            upload_dir = os.path.join(current_app.root_path, "static", "uploads", "profiles")
            os.makedirs(upload_dir, exist_ok=True)
            filename = secure_filename(f"user_{current_user.id}_{file.filename}")
            file.save(os.path.join(upload_dir, filename))
            data["profile_img"] = f"uploads/profiles/{filename}"

        if data:
            AuthService.update_profile(current_user.id, data)

        flash("Profile updated.", "success")
        return redirect(url_for("inventory.dashboard"))
    return redirect(url_for("inventory.dashboard"))
