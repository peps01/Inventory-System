from datetime import datetime


class InventoryItem:
    def __init__(self, item_data):
        self.id = str(item_data.get("_id")) if "_id" in item_data else None
        self.item_code = item_data.get("item_code")
        self.item_name = item_data.get("item_name")
        self.category = item_data.get("category")
        self.quantity = item_data.get("quantity", 0)
        self.price = item_data.get("price", 0.0)
        self.supplier = item_data.get("supplier")
        self.created_by = item_data.get("created_by")
        self.created_at = item_data.get("created_at", datetime.utcnow())
        self.updated_at = item_data.get("updated_at", datetime.utcnow())

    def to_dict(self):
        return {
            "item_code": self.item_code,
            "item_name": self.item_name,
            "category": self.category,
            "quantity": self.quantity,
            "price": self.price,
            "supplier": self.supplier,
            "created_by": self.created_by,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
