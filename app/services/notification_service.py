from app.repositories.notification_repository import NotificationRepository
from app.models.notification_model import Notification
from app.repositories.settings_repository import SettingsRepository


class NotificationService:
    @staticmethod
    def get_for_user(user_id):
        return [Notification(n) for n in NotificationRepository.find_unread_by_user(user_id)]

    @staticmethod
    def count_unread(user_id):
        return NotificationRepository.count_unread(user_id)

    @staticmethod
    def create(user_id, title, message, type="info"):
        NotificationRepository.create({
            "user_id": user_id, "title": title, "message": message, "type": type
        })

    @staticmethod
    def mark_read(notif_id):
        NotificationRepository.mark_read(notif_id)

    @staticmethod
    def mark_all_read(user_id):
        NotificationRepository.mark_all_read(user_id)

    @staticmethod
    def create_for_low_stock(item):
        settings = SettingsRepository.get()
        threshold = settings.get("low_stock_threshold", 10) if settings else 10
        if item.get("quantity", 0) <= threshold:
            from app.repositories.user_repository import UserRepository
            from app.extensions import mongo
            admins = list(mongo.db.users.find({"role": "admin"}))
            for admin in admins:
                NotificationService.create(
                    user_id=str(admin["_id"]),
                    title="Low Stock Alert",
                    message=f"'{item.get('item_name', 'Unknown')}' is low on stock ({item.get('quantity', 0)} remaining).",
                    type="warning"
                )
