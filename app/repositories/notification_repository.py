from app.extensions import mongo
from bson.objectid import ObjectId
from datetime import datetime


class NotificationRepository:
    collection = "notifications"

    @classmethod
    def find_by_user(cls, user_id, limit=20):
        return list(mongo.db[cls.collection].find({"user_id": user_id}).sort("created_at", -1).limit(limit))

    @classmethod
    def find_unread_by_user(cls, user_id):
        return list(mongo.db[cls.collection].find({"user_id": user_id, "read": False}).sort("created_at", -1))

    @classmethod
    def count_unread(cls, user_id):
        return mongo.db[cls.collection].count_documents({"user_id": user_id, "read": False})

    @classmethod
    def create(cls, data):
        data["created_at"] = data.get("created_at", datetime.utcnow())
        data["read"] = False
        return mongo.db[cls.collection].insert_one(data)

    @classmethod
    def mark_read(cls, notif_id):
        return mongo.db[cls.collection].update_one({"_id": ObjectId(notif_id)}, {"$set": {"read": True}})

    @classmethod
    def mark_all_read(cls, user_id):
        return mongo.db[cls.collection].update_many({"user_id": user_id, "read": False}, {"$set": {"read": True}})
