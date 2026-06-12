from flask_login import UserMixin


class User(UserMixin):
    def __init__(self, user_data):
        self.id = str(user_data["_id"])
        self.username = user_data.get("username")
        self.email = user_data.get("email")
        self.password = user_data.get("password")
        self.role = user_data.get("role", "user")
        self.full_name = user_data.get("full_name", "")
        self.gender = user_data.get("gender", "")
        self.contact_no = user_data.get("contact_no", "")
        self.address = user_data.get("address", "")
        self.profile_img = user_data.get("profile_img", "")
        self.created_at = user_data.get("created_at")

    @staticmethod
    def from_dict(user_data):
        return User(user_data) if user_data else None
