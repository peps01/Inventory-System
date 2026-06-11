from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from math import ceil
from app.inventory.forms import InventoryForm, StockForm
from app.services.inventory_service import InventoryService
from app.services.category_service import CategoryService
from app.services.supplier_service import SupplierService

inventory_bp = Blueprint("inventory", __name__, url_prefix="/inventory")


@inventory_bp.route("/")
@login_required
def dashboard():
    stats = InventoryService.get_dashboard_stats()
    recent_items = InventoryService.get_recent_items()
    return render_template("inventory/dashboard.html", stats=stats, items=recent_items)


@inventory_bp.route("/list")
@login_required
def inventory_list():
    page = request.args.get("page", 1, type=int)
    per_page = 15
    search = request.args.get("search", "")
    category = request.args.get("category", "")
    supplier = request.args.get("supplier", "")
    sort_by = request.args.get("sort_by", "created_at")
    sort_dir = -1 if request.args.get("sort_dir", "desc") == "desc" else 1

    items, total = InventoryService.get_filtered(search, category, supplier, sort_by, sort_dir, page, per_page)
    categories = InventoryService.get_categories()
    suppliers = InventoryService.get_suppliers()
    total_pages = ceil(total / per_page)

    return render_template("inventory/inventory_list.html",
                           items=items, page=page, total_pages=total_pages,
                           search=search, category_filter=category, supplier_filter=supplier,
                           sort_by=sort_by, sort_dir=sort_dir,
                           categories=categories, suppliers=suppliers, total=total)


@inventory_bp.route("/api/list")
@login_required
def inventory_api_list():
    page = request.args.get("page", 1, type=int)
    per_page = 15
    search = request.args.get("search", "")
    category = request.args.get("category", "")
    supplier = request.args.get("supplier", "")
    sort_by = request.args.get("sort_by", "created_at")
    sort_dir = -1 if request.args.get("sort_dir", "desc") == "desc" else 1

    items, total = InventoryService.get_filtered(search, category, supplier, sort_by, sort_dir, page, per_page)
    categories = InventoryService.get_categories()
    suppliers = InventoryService.get_suppliers()
    total_pages = ceil(total / per_page)

    rows_html = render_template("inventory/_table_rows.html", items=items, search=search)
    pagination_html = render_template("inventory/_pagination.html",
                                      page=page, total_pages=total_pages,
                                      search=search, category_filter=category,
                                      supplier_filter=supplier, sort_by=sort_by, sort_dir=sort_dir)

    return jsonify({
        "rows": rows_html,
        "pagination": pagination_html,
        "total": total,
        "page": page,
        "total_pages": total_pages,
    })


@inventory_bp.route("/<item_id>")
@login_required
def product_detail(item_id):
    item = InventoryService.get_by_id(item_id)
    if not item:
        flash("Item not found.", "danger")
        return redirect(url_for("inventory.inventory_list"))
    return render_template("inventory/product_detail.html", item=item)


@inventory_bp.route("/add", methods=["GET", "POST"])
@login_required
def add_item():
    form = InventoryForm()
    categories = CategoryService.get_all()
    suppliers = SupplierService.get_all()
    form.category.choices = [("", "Select category...")] + [(c.name, c.name) for c in categories]
    form.supplier.choices = [("", "Select supplier...")] + [(s.name, s.name) for s in suppliers]
    if form.validate_on_submit():
        InventoryService.create(
            item_code=form.item_code.data, item_name=form.item_name.data,
            category=form.category.data, quantity=form.quantity.data,
            price=form.price.data, supplier=form.supplier.data,
            created_by=current_user.id,
        )
        flash("Item added successfully!", "success")
        return redirect(url_for("inventory.inventory_list"))
    return render_template("inventory/add_item.html", form=form, categories=categories)


@inventory_bp.route("/edit/<item_id>", methods=["GET", "POST"])
@login_required
def edit_item(item_id):
    item = InventoryService.get_by_id(item_id)
    if not item:
        flash("Item not found.", "danger")
        return redirect(url_for("inventory.inventory_list"))

    form = InventoryForm(obj=item)
    categories = CategoryService.get_all()
    suppliers = SupplierService.get_all()
    form.category.choices = [("", "Select category...")] + [(c.name, c.name) for c in categories]
    form.supplier.choices = [("", "Select supplier...")] + [(s.name, s.name) for s in suppliers]
    if form.validate_on_submit():
        InventoryService.update(
            item_id=item_id, item_code=form.item_code.data,
            item_name=form.item_name.data, category=form.category.data,
            quantity=form.quantity.data, price=form.price.data,
            supplier=form.supplier.data, performed_by=current_user.id,
        )
        flash("Item updated successfully!", "success")
        return redirect(url_for("inventory.inventory_list"))
    return render_template("inventory/edit_item.html", form=form, item=item, categories=categories)


@inventory_bp.route("/delete/<item_id>")
@login_required
def delete_item(item_id):
    InventoryService.delete(item_id, performed_by=current_user.id)
    flash("Item deleted successfully!", "success")
    return redirect(url_for("inventory.inventory_list"))


@inventory_bp.route("/stock-in/<item_id>", methods=["GET", "POST"])
@login_required
def stock_in(item_id):
    item = InventoryService.get_by_id(item_id)
    if not item:
        flash("Item not found.", "danger")
        return redirect(url_for("inventory.inventory_list"))

    form = StockForm()
    if form.validate_on_submit():
        InventoryService.stock_in(item_id, form.quantity.data, current_user.id, form.notes.data or "")
        flash(f"Added {form.quantity.data} units to {item.item_name}.", "success")
        return redirect(url_for("inventory.inventory_list"))

    return render_template("inventory/stock_in.html", form=form, item=item)


@inventory_bp.route("/stock-out/<item_id>", methods=["GET", "POST"])
@login_required
def stock_out(item_id):
    item = InventoryService.get_by_id(item_id)
    if not item:
        flash("Item not found.", "danger")
        return redirect(url_for("inventory.inventory_list"))

    form = StockForm()
    if form.validate_on_submit():
        if form.quantity.data > item.quantity:
            flash(f"Cannot deduct more than available stock ({item.quantity}).", "danger")
            return render_template("inventory/stock_out.html", form=form, item=item)
        InventoryService.stock_out(item_id, form.quantity.data, current_user.id, form.notes.data or "")
        flash(f"Deducted {form.quantity.data} units from {item.item_name}.", "success")
        return redirect(url_for("inventory.inventory_list"))

    return render_template("inventory/stock_out.html", form=form, item=item)
