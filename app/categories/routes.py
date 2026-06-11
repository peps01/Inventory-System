from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app.services.category_service import CategoryService
from app.models.category_model import Category

categories_bp = Blueprint("categories", __name__, url_prefix="/categories")


@categories_bp.route("/")
@login_required
def category_list():
    categories = CategoryService.get_all()
    return render_template("categories/category_list.html", categories=categories)


@categories_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_category():
    if request.method == "POST":
        name = request.form.get("name")
        description = request.form.get("description", "")
        if not name:
            flash("Category name is required.", "danger")
            return render_template("categories/add_category.html")
        success, msg = CategoryService.create(name, description)
        flash(msg, "success" if success else "danger")
        if success:
            return redirect(url_for("categories.category_list"))
    return render_template("categories/add_category.html")


@categories_bp.route("/edit/<cat_id>", methods=["GET", "POST"])
@login_required
def edit_category(cat_id):
    category = CategoryService.get_by_id(cat_id)
    if not category:
        flash("Category not found.", "danger")
        return redirect(url_for("categories.category_list"))
    if request.method == "POST":
        name = request.form.get("name")
        description = request.form.get("description", "")
        success, msg = CategoryService.update(cat_id, name, description)
        flash(msg, "success" if success else "danger")
        return redirect(url_for("categories.category_list"))
    return render_template("categories/edit_category.html", category=category)


@categories_bp.route("/delete/<cat_id>")
@login_required
def delete_category(cat_id):
    success, msg = CategoryService.delete(cat_id)
    flash(msg, "success" if success else "danger")
    return redirect(url_for("categories.category_list"))
