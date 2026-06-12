from flask import Blueprint, jsonify
from flask_login import login_required, current_user
from app.services.notification_service import NotificationService

notifications_bp = Blueprint("notifications", __name__, url_prefix="/notifications")


@notifications_bp.route("/unread")
@login_required
def unread():
    notifs = NotificationService.get_for_user(current_user.id)
    count = NotificationService.count_unread(current_user.id)
    return jsonify({
        "count": count,
        "notifications": [{
            "id": n.id,
            "title": n.title,
            "message": n.message,
            "type": n.type,
            "created_at": n.created_at.isoformat() if n.created_at else "",
        } for n in notifs],
    })


@notifications_bp.route("/mark-read/<notif_id>", methods=["POST"])
@login_required
def mark_read(notif_id):
    NotificationService.mark_read(notif_id)
    return jsonify({"success": True})


@notifications_bp.route("/mark-all-read", methods=["POST"])
@login_required
def mark_all_read():
    NotificationService.mark_all_read(current_user.id)
    return jsonify({"success": True})
