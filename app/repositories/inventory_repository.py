from app.extensions import mongo
from bson.objectid import ObjectId


class InventoryRepository:
    collection = "inventory"

    @classmethod
    def find_all(cls):
        return list(mongo.db[cls.collection].find().sort("created_at", -1))

    @classmethod
    def find_by_id(cls, item_id):
        return mongo.db[cls.collection].find_one({"_id": ObjectId(item_id)})

    @classmethod
    def find_filtered(cls, search="", category="", supplier="", sort_by="created_at", sort_dir=-1, page=1, per_page=20):
        query = {}
        if search:
            query["$or"] = [
                {"item_name": {"$regex": search, "$options": "i"}},
                {"item_code": {"$regex": search, "$options": "i"}},
            ]
        if category:
            query["category"] = category
        if supplier:
            query["supplier"] = supplier

        total = mongo.db[cls.collection].count_documents(query)
        items = list(mongo.db[cls.collection].find(query).sort(sort_by, sort_dir).skip((page - 1) * per_page).limit(per_page))
        return items, total

    @classmethod
    def create(cls, item_data):
        return mongo.db[cls.collection].insert_one(item_data)

    @classmethod
    def update(cls, item_id, item_data):
        return mongo.db[cls.collection].update_one(
            {"_id": ObjectId(item_id)}, {"$set": item_data}
        )

    @classmethod
    def delete(cls, item_id):
        return mongo.db[cls.collection].delete_one({"_id": ObjectId(item_id)})

    @classmethod
    def count(cls):
        return mongo.db[cls.collection].count_documents({})

    @classmethod
    def total_quantity(cls):
        result = list(mongo.db[cls.collection].aggregate([
            {"$group": {"_id": None, "total": {"$sum": "$quantity"}}}
        ]))
        return result[0]["total"] if result else 0

    @classmethod
    def total_value(cls):
        result = list(mongo.db[cls.collection].aggregate([
            {"$group": {"_id": None, "total": {"$sum": {"$multiply": ["$quantity", "$price"]}}}}
        ]))
        return result[0]["total"] if result else 0

    @classmethod
    def count_low_stock(cls, threshold=10):
        return mongo.db[cls.collection].count_documents({"quantity": {"$lt": threshold}})

    @classmethod
    def distinct_categories(cls):
        return mongo.db[cls.collection].distinct("category")

    @classmethod
    def distinct_suppliers(cls):
        return mongo.db[cls.collection].distinct("supplier")

    @classmethod
    def find_recent(cls, limit=5):
        return list(mongo.db[cls.collection].find().sort("created_at", -1).limit(limit))
