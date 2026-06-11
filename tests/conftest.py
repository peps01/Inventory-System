import pytest
from app import create_app
from app.extensions import bcrypt
from app.repositories.user_repository import UserRepository
from app.repositories.inventory_repository import InventoryRepository
from app.repositories.category_repository import CategoryRepository
from app.repositories.supplier_repository import SupplierRepository
from app.repositories.settings_repository import SettingsRepository
from app.repositories.log_repository import LogRepository
from app.repositories.notification_repository import NotificationRepository
from datetime import datetime


TEST_DB_URI = "mongodb://localhost:27017/inventory_test"


@pytest.fixture
def app():
    app = create_app()
    app.config["TESTING"] = True
    app.config["WTF_CSRF_ENABLED"] = False
    app.config["MONGO_URI"] = TEST_DB_URI
    return app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def runner(app):
    return app.test_cli_runner()


@pytest.fixture
def db(app):
    with app.app_context():
        from app.extensions import mongo
        yield mongo.db
        mongo.db.users.delete_many({})
        mongo.db.inventory.delete_many({})
        mongo.db.categories.delete_many({})
        mongo.db.suppliers.delete_many({})
        mongo.db.settings.delete_many({})
        mongo.db.inventory_logs.delete_many({})
        mongo.db.notifications.delete_many({})


@pytest.fixture
def seeded_user(db):
    hashed = bcrypt.generate_password_hash("test123").decode("utf-8")
    UserRepository.create({
        "username": "testuser",
        "email": "test@example.com",
        "password": hashed,
        "role": "user",
        "created_at": datetime.utcnow(),
    })
    return UserRepository.find_by_username("testuser")


@pytest.fixture
def seeded_admin(db):
    hashed = bcrypt.generate_password_hash("admin123").decode("utf-8")
    UserRepository.create({
        "username": "testadmin",
        "email": "admin@example.com",
        "password": hashed,
        "role": "admin",
        "created_at": datetime.utcnow(),
    })
    return UserRepository.find_by_username("testadmin")


@pytest.fixture
def logged_in_client(client, seeded_user):
    client.post("/auth/login", data={
        "username": "testuser", "password": "test123"
    })
    return client


@pytest.fixture
def admin_client(client, seeded_admin):
    client.post("/auth/login", data={
        "username": "testadmin", "password": "admin123"
    })
    return client


@pytest.fixture
def seeded_inventory(db, seeded_user):
    uid = str(seeded_user["_id"])
    items = [
        {"item_code": "TST001", "item_name": "Test Item 1", "category": "Electronics",
         "quantity": 50, "price": 100.0, "supplier": "Test Supplier",
         "created_by": uid, "created_at": datetime.utcnow(), "updated_at": datetime.utcnow()},
        {"item_code": "TST002", "item_name": "Test Item 2", "category": "Office Supplies",
         "quantity": 3, "price": 25.0, "supplier": "Test Supplier",
         "created_by": uid, "created_at": datetime.utcnow(), "updated_at": datetime.utcnow()},
        {"item_code": "TST003", "item_name": "Test Item 3", "category": "Furniture",
         "quantity": 0, "price": 500.0, "supplier": "Another Supplier",
         "created_by": uid, "created_at": datetime.utcnow(), "updated_at": datetime.utcnow()},
    ]
    InventoryRepository.create(items[0])
    InventoryRepository.create(items[1])
    InventoryRepository.create(items[2])
    return items
