from datetime import datetime


class Supplier:
    def __init__(self, data):
        self.id = str(data.get("_id")) if "_id" in data else None
        self.name = data.get("name")
        self.contact_person = data.get("contact_person", "")
        self.phone = data.get("phone", "")
        self.email = data.get("email", "")
        self.address = data.get("address", "")
        self.created_at = data.get("created_at", datetime.utcnow())

    def to_dict(self):
        return {
            "name": self.name,
            "contact_person": self.contact_person,
            "phone": self.phone,
            "email": self.email,
            "address": self.address,
            "created_at": self.created_at,
        }
