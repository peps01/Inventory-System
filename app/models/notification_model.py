from datetime import datetime


class Notification:
    def __init__(self, data):
        self.id = str(data.get("_id")) if "_id" in data else None
        self.user_id = data.get("user_id")
        self.title = data.get("title")
        self.message = data.get("message")
        self.type = data.get("type", "info")
        self.read = data.get("read", False)
        self.created_at = data.get("created_at", datetime.utcnow())

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "title": self.title,
            "message": self.message,
            "type": self.type,
            "read": self.read,
            "created_at": self.created_at,
        }
