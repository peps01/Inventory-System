from app.extensions import mongo
from datetime import datetime


class LogRepository:
    collection = "inventory_logs"

    @classmethod
    def find_all(cls, limit=50):
        return list(mongo.db[cls.collection].find().sort("timestamp", -1).limit(limit))

    @classmethod
    def create(cls, data):
        data["timestamp"] = data.get("timestamp", datetime.utcnow())
        return mongo.db[cls.collection].insert_one(data)

    @classmethod
    def count(cls):
        return mongo.db[cls.collection].count_documents({})
