from datetime import datetime

from app.extensions import bcrypt
from app.repositories.user_repository import UserRepository
from app.models.user_model import User


class AuthService:
    @staticmethod
    def register(username, email, password, full_name="", gender=""):
        if UserRepository.find_by_username(username):
            return False, "Username already exists."
        if UserRepository.find_by_email(email):
            return False, "Email already registered."

        hashed_pw = bcrypt.generate_password_hash(password).decode("utf-8")
        user_data = {
            "username": username,
            "email": email,
            "password": hashed_pw,
            "full_name": full_name,
            "gender": gender,
            "contact_no": "",
            "address": "",
            "profile_img": "",
            "role": "user",
            "created_at": datetime.utcnow(),
        }
        UserRepository.create(user_data)
        return True, "Registration successful."

    @staticmethod
    def update_profile(user_id, data):
        UserRepository.update(user_id, data)
        return True, "Profile updated."

    @staticmethod
    def login(username, password):
        user_data = UserRepository.find_by_username(username)
        if not user_data:
            return None, "Invalid username or password."

        user = User(user_data)
        if not bcrypt.check_password_hash(user.password, password):
            return None, "Invalid username or password."

        return user, "Login successful."
