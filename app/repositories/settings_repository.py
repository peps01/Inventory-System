from app.extensions import mongo
from bson.objectid import ObjectId


class SettingsRepository:
    collection = "settings"

    @classmethod
    def get(cls):
        data = mongo.db[cls.collection].find_one()
        return data

    @classmethod
    def upsert(cls, data):
        existing = mongo.db[cls.collection].find_one()
        if existing:
            mongo.db[cls.collection].update_one({"_id": existing["_id"]}, {"$set": data})
        else:
            mongo.db[cls.collection].insert_one(data)
