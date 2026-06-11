from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app.services.supplier_service import SupplierService

suppliers_bp = Blueprint("suppliers", __name__, url_prefix="/suppliers")


@suppliers_bp.route("/")
@login_required
def supplier_list():
    suppliers = SupplierService.get_all()
    return render_template("suppliers/supplier_list.html", suppliers=suppliers)


@suppliers_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_supplier():
    if request.method == "POST":
        name = request.form.get("name")
        contact_person = request.form.get("contact_person", "")
        phone = request.form.get("phone", "")
        email = request.form.get("email", "")
        address = request.form.get("address", "")
        if not name:
            flash("Supplier name is required.", "danger")
            return render_template("suppliers/add_supplier.html")
        success, msg = SupplierService.create(name, contact_person, phone, email, address)
        flash(msg, "success" if success else "danger")
        if success:
            return redirect(url_for("suppliers.supplier_list"))
    return render_template("suppliers/add_supplier.html")


@suppliers_bp.route("/<sup_id>")
@login_required
def supplier_detail(sup_id):
    supplier = SupplierService.get_by_id(sup_id)
    if not supplier:
        flash("Supplier not found.", "danger")
        return redirect(url_for("suppliers.supplier_list"))
    return render_template("suppliers/supplier_detail.html", supplier=supplier)


@suppliers_bp.route("/edit/<sup_id>", methods=["GET", "POST"])
@login_required
def edit_supplier(sup_id):
    supplier = SupplierService.get_by_id(sup_id)
    if not supplier:
        flash("Supplier not found.", "danger")
        return redirect(url_for("suppliers.supplier_list"))
    if request.method == "POST":
        name = request.form.get("name")
        contact_person = request.form.get("contact_person", "")
        phone = request.form.get("phone", "")
        email = request.form.get("email", "")
        address = request.form.get("address", "")
        success, msg = SupplierService.update(sup_id, name, contact_person, phone, email, address)
        flash(msg, "success" if success else "danger")
        return redirect(url_for("suppliers.supplier_list"))
    return render_template("suppliers/edit_supplier.html", supplier=supplier)


@suppliers_bp.route("/delete/<sup_id>")
@login_required
def delete_supplier(sup_id):
    success, msg = SupplierService.delete(sup_id)
    flash(msg, "success" if success else "danger")
    return redirect(url_for("suppliers.supplier_list"))
