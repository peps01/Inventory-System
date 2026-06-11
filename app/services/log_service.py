from app.repositories.log_repository import LogRepository
from app.models.inventory_log_model import InventoryLog


class LogService:
    @staticmethod
    def get_recent(limit=50):
        return [InventoryLog(log) for log in LogRepository.find_all(limit)]

    @staticmethod
    def log_action(item_id, item_name, action, quantity_change, performed_by, notes=""):
        LogRepository.create({
            "item_id": item_id, "item_name": item_name, "action": action,
            "quantity_change": quantity_change, "performed_by": performed_by,
            "notes": notes
        })

    @staticmethod
    def count():
        return LogRepository.count()
