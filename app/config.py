import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "inv-pro-8f3a2c9e1b7d4f6a0c5e3d8b2a7f1c4e")
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/inventory_db")
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
