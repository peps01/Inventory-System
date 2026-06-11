import bcrypt
from datetime import datetime
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/inventory_db")
client = MongoClient(MONGO_URI)
db = client.get_database()


def hash_password(password):
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def seed_users():
    db.users.delete_many({})
    users = [
        {"username": "admin", "email": "admin@example.com",
         "password": hash_password("admin123"), "role": "admin",
         "full_name": "Administrator", "gender": "Male",
         "contact_no": "+1-555-0100", "address": "123 Admin St, Office City",
         "profile_img": "", "created_at": datetime.utcnow()},
        {"username": "user1", "email": "user1@example.com",
         "password": hash_password("user123"), "role": "user",
         "full_name": "Staff User", "gender": "Female",
         "contact_no": "+1-555-0200", "address": "456 Staff Ave, Worktown",
         "profile_img": "", "created_at": datetime.utcnow()},
    ]
    db.users.insert_many(users)
    print("✓ 2 users seeded (admin/admin123, user1/user123)")


def seed_categories():
    db.categories.delete_many({})
    categories = [
        {"name": "Electronics", "description": "Electronic devices and accessories", "created_at": datetime.utcnow()},
        {"name": "Office Supplies", "description": "Paper, pens, and office essentials", "created_at": datetime.utcnow()},
        {"name": "Furniture", "description": "Desks, chairs, and office furniture", "created_at": datetime.utcnow()},
        {"name": "Networking", "description": "Cables, routers, and network equipment", "created_at": datetime.utcnow()},
    ]
    db.categories.insert_many(categories)
    print("✓ 4 categories seeded")


def seed_suppliers():
    db.suppliers.delete_many({})
    suppliers = [
        {"name": "Dell Technologies", "contact_person": "Jane Smith", "phone": "+1-800-DELL",
         "email": "sales@dell.com", "address": "Round Rock, TX", "created_at": datetime.utcnow()},
        {"name": "Apple Inc.", "contact_person": "Tim Cook", "phone": "+1-800-APPL",
         "email": "sales@apple.com", "address": "Cupertino, CA", "created_at": datetime.utcnow()},
        {"name": "Samsung Electronics", "contact_person": "Mike Kim", "phone": "+1-800-SAMSUNG",
         "email": "sales@samsung.com", "address": "Suwon, South Korea", "created_at": datetime.utcnow()},
        {"name": "Office Depot", "contact_person": "Sarah Lee", "phone": "+1-800-OFFICE",
         "email": "sales@officedepot.com", "address": "Boca Raton, FL", "created_at": datetime.utcnow()},
        {"name": "IKEA", "contact_person": "Ingvar Kamprad", "phone": "+1-800-IKEA",
         "email": "sales@ikea.com", "address": "Älmhult, Sweden", "created_at": datetime.utcnow()},
    ]
    db.suppliers.insert_many(suppliers)
    print("✓ 5 suppliers seeded")


def seed_inventory():
    db.inventory.delete_many({})
    user = db.users.find_one({"username": "user1"})
    created_by = str(user["_id"])

    items = [
        {"item_code": "LAP001", "item_name": "Dell XPS 15 Laptop", "category": "Electronics", "quantity": 10, "price": 1299.99, "supplier": "Dell Technologies"},
        {"item_code": "LAP002", "item_name": "MacBook Pro 14", "category": "Electronics", "quantity": 5, "price": 1999.99, "supplier": "Apple Inc."},
        {"item_code": "MON001", "item_name": "27-inch 4K Monitor", "category": "Electronics", "quantity": 15, "price": 449.99, "supplier": "Samsung Electronics"},
        {"item_code": "PRN001", "item_name": "HP LaserJet Pro", "category": "Electronics", "quantity": 3, "price": 299.99, "supplier": "HP Inc."},
        {"item_code": "PAP001", "item_name": "A4 Printer Paper (5000 sheets)", "category": "Office Supplies", "quantity": 50, "price": 45.99, "supplier": "Office Depot"},
        {"item_code": "PEN001", "item_name": "Ballpoint Pens (box of 50)", "category": "Office Supplies", "quantity": 100, "price": 12.99, "supplier": "Office Depot"},
        {"item_code": "DSK001", "item_name": "Standing Desk", "category": "Furniture", "quantity": 8, "price": 599.99, "supplier": "IKEA"},
        {"item_code": "CHR001", "item_name": "Ergonomic Office Chair", "category": "Furniture", "quantity": 12, "price": 349.99, "supplier": "IKEA"},
        {"item_code": "NET001", "item_name": "Cat6 Ethernet Cable (10ft)", "category": "Networking", "quantity": 200, "price": 8.99, "supplier": "Office Depot"},
        {"item_code": "NET002", "item_name": "Wi-Fi 6 Router", "category": "Networking", "quantity": 7, "price": 189.99, "supplier": "Samsung Electronics"},
    ]

    inventory_items = []
    for item in items:
        inventory_items.append({
            "item_code": item["item_code"], "item_name": item["item_name"],
            "category": item["category"], "quantity": item["quantity"],
            "price": item["price"], "supplier": item["supplier"],
            "created_by": created_by, "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        })
    db.inventory.insert_many(inventory_items)
    print("✓ 10 inventory items seeded")


def seed_settings():
    db.settings.delete_many({})
    db.settings.insert_one({
        "company_name": "Inventory Pro",
        "currency": "USD",
        "timezone": "UTC",
        "low_stock_threshold": 10,
        "updated_at": datetime.utcnow(),
    })
    print("✓ Default settings seeded")


if __name__ == "__main__":
    print("\n=== Seeding Inventory Database ===\n")
    seed_users()
    seed_categories()
    seed_suppliers()
    seed_inventory()
    seed_settings()
    print("\n✓ Seeding complete!\n")
