from datetime import datetime


class InventoryLog:
    def __init__(self, data):
        self.id = str(data.get("_id")) if "_id" in data else None
        self.item_id = data.get("item_id")
        self.item_name = data.get("item_name")
        self.action = data.get("action")
        self.quantity_change = data.get("quantity_change", 0)
        self.performed_by = data.get("performed_by")
        self.notes = data.get("notes", "")
        self.timestamp = data.get("timestamp", datetime.utcnow())

    def to_dict(self):
        return {
            "item_id": self.item_id,
            "item_name": self.item_name,
            "action": self.action,
            "quantity_change": self.quantity_change,
            "performed_by": self.performed_by,
            "notes": self.notes,
            "timestamp": self.timestamp,
        }
