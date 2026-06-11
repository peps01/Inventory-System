from datetime import datetime


class SystemSettings:
    def __init__(self, data):
        self.id = str(data.get("_id")) if "_id" in data else None
        self.company_name = data.get("company_name", "Inventory Pro")
        self.currency = data.get("currency", "USD")
        self.timezone = data.get("timezone", "UTC")
        self.low_stock_threshold = data.get("low_stock_threshold", 10)
        self.updated_at = data.get("updated_at", datetime.utcnow())

    def to_dict(self):
        return {
            "company_name": self.company_name,
            "currency": self.currency,
            "timezone": self.timezone,
            "low_stock_threshold": self.low_stock_threshold,
            "updated_at": self.updated_at,
        }
