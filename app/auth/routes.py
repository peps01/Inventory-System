from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required

from app.auth.forms import RegisterForm, LoginForm
from app.services.auth_service import AuthService

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        success, message = AuthService.register(
            form.username.data, form.email.data, form.password.data,
            form.full_name.data, form.gender.data
        )
        flash(message, "success" if success else "danger")
        if success:
            return redirect(url_for("auth.login"))
    return render_template("auth/register.html", form=form)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user, message = AuthService.login(form.username.data, form.password.data)
        if user:
            login_user(user)
            flash(message, "success")
            next_page = request.args.get("next")
            return redirect(next_page or url_for("inventory.dashboard"))
        flash(message, "danger")
    return render_template("auth/login.html", form=form)


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))
