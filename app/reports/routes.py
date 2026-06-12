import csv
import io
from flask import Blueprint, render_template, request, Response
from flask_login import login_required
from app.services.inventory_service import InventoryService
from app.services.log_service import LogService
from app.repositories.inventory_repository import InventoryRepository

reports_bp = Blueprint("reports", __name__, url_prefix="/reports")


@reports_bp.route("/")
@login_required
def reports_home():
    return render_template("reports/reports.html")


@reports_bp.route("/inventory")
@login_required
def inventory_report():
    items = InventoryService.get_all()
    total_value = sum(item.price * item.quantity for item in items)
    return render_template("reports/inventory_report.html", items=items, total_value=total_value)


@reports_bp.route("/low-stock")
@login_required
def low_stock_report():
    threshold = request.args.get("threshold", 0, type=int)
    if threshold <= 0:
        threshold = InventoryService.get_low_stock_threshold()
    items = InventoryRepository.find_all()
    low_stock = [i for i in items if i.get("quantity", 0) < threshold]
    return render_template("reports/low_stock_report.html", items=low_stock, threshold=threshold)


@reports_bp.route("/logs")
@login_required
def activity_logs():
    logs = LogService.get_recent(100)
    return render_template("reports/activity_logs.html", logs=logs)


def make_csv(headers, rows):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(headers)
    for row in rows:
        writer.writerow(row)
    return output.getvalue()


@reports_bp.route("/export/inventory")
@login_required
def export_inventory_csv():
    items = InventoryService.get_all()
    rows = [(i.item_code, i.item_name, i.category, i.quantity, i.price, i.supplier) for i in items]
    csv_data = make_csv(["Code", "Product", "Category", "Quantity", "Price", "Supplier"], rows)
    return Response(csv_data, mimetype="text/csv",
                    headers={"Content-Disposition": "attachment;filename=inventory_report.csv"})


@reports_bp.route("/export/low-stock")
@login_required
def export_low_stock_csv():
    threshold = request.args.get("threshold", 0, type=int)
    if threshold <= 0:
        threshold = InventoryService.get_low_stock_threshold()
    items = InventoryRepository.find_all()
    low_stock = [i for i in items if i.get("quantity", 0) < threshold]
    rows = [(i["item_code"], i["item_name"], i["category"], i["quantity"], i["supplier"]) for i in low_stock]
    csv_data = make_csv(["Code", "Product", "Category", "Quantity", "Supplier"], rows)
    return Response(csv_data, mimetype="text/csv",
                    headers={"Content-Disposition": "attachment;filename=low_stock_report.csv"})


@reports_bp.route("/export/logs")
@login_required
def export_logs_csv():
    logs = LogService.get_recent(1000)
    rows = [(l.timestamp.strftime("%Y-%m-%d %H:%M") if l.timestamp else "",
             l.item_name, l.action, l.quantity_change, l.notes or "") for l in logs]
    csv_data = make_csv(["Time", "Item", "Action", "Qty Change", "Notes"], rows)
    return Response(csv_data, mimetype="text/csv",
                    headers={"Content-Disposition": "attachment;filename=activity_logs.csv"})
