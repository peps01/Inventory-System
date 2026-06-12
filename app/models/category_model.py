from datetime import datetime


class Category:
    def __init__(self, data):
        self.id = str(data.get("_id")) if "_id" in data else None
        self.name = data.get("name")
        self.description = data.get("description", "")
        self.created_at = data.get("created_at", datetime.utcnow())

    def to_dict(self):
        return {
            "name": self.name,
            "description": self.description,
            "created_at": self.created_at,
        }
