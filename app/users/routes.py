from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app.middleware.auth_middleware import admin_required
from app.services.auth_service import AuthService
from app.repositories.user_repository import UserRepository
from app.models.user_model import User
from app.extensions import bcrypt


users_bp = Blueprint("users", __name__, url_prefix="/users")


@users_bp.route("/")
@login_required
@admin_required
def user_list():
    from app.extensions import mongo
    users_data = list(mongo.db.users.find().sort("created_at", -1))
    return render_template("users/user_list.html", users=[User(u) for u in users_data])


@users_bp.route("/add", methods=["GET", "POST"])
@login_required
@admin_required
def add_user():
    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")
        role = request.form.get("role", "user")
        full_name = request.form.get("full_name", "")
        gender = request.form.get("gender", "")
        contact_no = request.form.get("contact_no", "")
        address = request.form.get("address", "")

        if not username or not email or not password:
            flash("Username, email, and password are required.", "danger")
            return render_template("users/add_user.html")

        success, msg = AuthService.register(username, email, password, full_name, gender)
        if success:
            from app.extensions import mongo
            user = mongo.db.users.find_one({"username": username})
            if user:
                from bson.objectid import ObjectId
                mongo.db.users.update_one(
                    {"_id": user["_id"]},
                    {"$set": {"role": role, "contact_no": contact_no, "address": address}}
                )
            flash("User created successfully.", "success")
            return redirect(url_for("users.user_list"))
        flash(msg, "danger")
    return render_template("users/add_user.html")


@users_bp.route("/edit/<user_id>", methods=["GET", "POST"])
@login_required
@admin_required
def edit_user(user_id):
    user_data = UserRepository.find_by_id(user_id)
    if not user_data:
        flash("User not found.", "danger")
        return redirect(url_for("users.user_list"))

    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get("email")
        role = request.form.get("role", "user")
        full_name = request.form.get("full_name", "")
        gender = request.form.get("gender", "")
        contact_no = request.form.get("contact_no", "")
        address = request.form.get("address", "")
        new_password = request.form.get("new_password")

        data = {
            "username": username,
            "email": email,
            "role": role,
            "full_name": full_name,
            "gender": gender,
            "contact_no": contact_no,
            "address": address,
        }

        if new_password:
            data["password"] = bcrypt.generate_password_hash(new_password).decode("utf-8")

        UserRepository.update(user_id, data)
        flash("User updated successfully.", "success")
        return redirect(url_for("users.user_list"))

    return render_template("users/edit_user.html", user=User(user_data))


@users_bp.route("/delete/<user_id>")
@login_required
@admin_required
def delete_user(user_id):
    from app.extensions import mongo
    from bson.objectid import ObjectId
    mongo.db.users.delete_one({"_id": ObjectId(user_id)})
    flash("User deleted.", "success")
    return redirect(url_for("users.user_list"))