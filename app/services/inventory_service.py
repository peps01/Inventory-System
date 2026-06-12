from datetime import datetime
from app.repositories.inventory_repository import InventoryRepository
from app.models.inventory_model import InventoryItem
from app.services.log_service import LogService
from app.services.notification_service import NotificationService
from app.repositories.settings_repository import SettingsRepository


class InventoryService:
    @staticmethod
    def get_all():
        items = InventoryRepository.find_all()
        return [InventoryItem(item) for item in items]

    @staticmethod
    def get_filtered(search="", category="", supplier="", sort_by="created_at", sort_dir=-1, page=1, per_page=20):
        items, total = InventoryRepository.find_filtered(search, category, supplier, sort_by, sort_dir, page, per_page)
        return [InventoryItem(item) for item in items], total

    @staticmethod
    def get_by_id(item_id):
        data = InventoryRepository.find_by_id(item_id)
        return InventoryItem(data) if data else None

    @staticmethod
    def create(item_code, item_name, category, quantity, price, supplier, created_by):
        item_data = {
            "item_code": item_code,
            "item_name": item_name,
            "category": category,
            "quantity": int(quantity),
            "price": float(price),
            "supplier": supplier,
            "created_by": created_by,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        }
        result = InventoryRepository.create(item_data)
        LogService.log_action(str(result.inserted_id), item_name, "created", int(quantity), created_by)
        return result

    @staticmethod
    def update(item_id, item_code, item_name, category, quantity, price, supplier, performed_by=None):
        old = InventoryRepository.find_by_id(item_id)
        item_data = {
            "item_code": item_code,
            "item_name": item_name,
            "category": category,
            "quantity": int(quantity),
            "price": float(price),
            "supplier": supplier,
            "updated_at": datetime.utcnow(),
        }
        result = InventoryRepository.update(item_id, item_data)
        if old and performed_by:
            qty_diff = int(quantity) - old.get("quantity", 0)
            if qty_diff != 0:
                LogService.log_action(item_id, item_name, "quantity_adjusted", qty_diff, performed_by)
        return result

    @staticmethod
    def delete(item_id, performed_by=None):
        item = InventoryRepository.find_by_id(item_id)
        if item and performed_by:
            LogService.log_action(item_id, item.get("item_name", ""), "deleted", -item.get("quantity", 0), performed_by)
        return InventoryRepository.delete(item_id)

    @staticmethod
    def get_low_stock_threshold():
        settings = SettingsRepository.get()
        return settings.get("low_stock_threshold", 10) if settings else 10

    @staticmethod
    def get_dashboard_stats():
        threshold = InventoryService.get_low_stock_threshold()
        return {
            "total_items": InventoryRepository.count(),
            "total_quantity": InventoryRepository.total_quantity(),
            "total_value": InventoryRepository.total_value(),
            "low_stock": InventoryRepository.count_low_stock(threshold),
            "categories": len(InventoryRepository.distinct_categories()),
        }

    @staticmethod
    def get_recent_items(limit=5):
        items = InventoryRepository.find_recent(limit)
        return [InventoryItem(item) for item in items]

    @staticmethod
    def stock_in(item_id, quantity, performed_by, notes=""):
        item = InventoryRepository.find_by_id(item_id)
        new_qty = item["quantity"] + int(quantity)
        InventoryRepository.update(item_id, {"quantity": new_qty, "updated_at": datetime.utcnow()})
        LogService.log_action(item_id, item.get("item_name", ""), "stock_in", int(quantity), performed_by, notes)
        return True

    @staticmethod
    def stock_out(item_id, quantity, performed_by, notes=""):
        item = InventoryRepository.find_by_id(item_id)
        new_qty = item["quantity"] - int(quantity)
        InventoryRepository.update(item_id, {"quantity": new_qty, "updated_at": datetime.utcnow()})
        LogService.log_action(item_id, item.get("item_name", ""), "stock_out", -int(quantity), performed_by, notes)
        NotificationService.create_for_low_stock(item)
        return True

    @staticmethod
    def get_categories():
        return InventoryRepository.distinct_categories()

    @staticmethod
    def get_suppliers():
        return InventoryRepository.distinct_suppliers()
