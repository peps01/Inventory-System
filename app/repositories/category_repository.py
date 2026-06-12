from app.extensions import mongo
from bson.objectid import ObjectId


class CategoryRepository:
    collection = "categories"

    @classmethod
    def find_all(cls):
        return list(mongo.db[cls.collection].find().sort("name", 1))

    @classmethod
    def find_by_id(cls, cat_id):
        return mongo.db[cls.collection].find_one({"_id": ObjectId(cat_id)})

    @classmethod
    def find_by_name(cls, name):
        return mongo.db[cls.collection].find_one({"name": name})

    @classmethod
    def create(cls, data):
        return mongo.db[cls.collection].insert_one(data)

    @classmethod
    def update(cls, cat_id, data):
        return mongo.db[cls.collection].update_one({"_id": ObjectId(cat_id)}, {"$set": data})

    @classmethod
    def delete(cls, cat_id):
        return mongo.db[cls.collection].delete_one({"_id": ObjectId(cat_id)})

    @classmethod
    def count(cls):
        return mongo.db[cls.collection].count_documents({})
