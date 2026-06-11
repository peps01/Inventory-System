from app.extensions import mongo


class UserRepository:
    collection = "users"

    @classmethod
    def find_by_username(cls, username):
        return mongo.db[cls.collection].find_one({"username": username})

    @classmethod
    def find_by_email(cls, email):
        return mongo.db[cls.collection].find_one({"email": email})

    @classmethod
    def find_by_id(cls, user_id):
        from bson.objectid import ObjectId
        return mongo.db[cls.collection].find_one({"_id": ObjectId(user_id)})

    @classmethod
    def create(cls, user_data):
        return mongo.db[cls.collection].insert_one(user_data)

    @classmethod
    def update(cls, user_id, data):
        from bson.objectid import ObjectId
        return mongo.db[cls.collection].update_one(
            {"_id": ObjectId(user_id)}, {"$set": data}
        )

    @classmethod
    def count(cls):
        return mongo.db[cls.collection].count_documents({})
