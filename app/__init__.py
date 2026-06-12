from flask import Flask, redirect, url_for

from app.config import Config
from app.extensions import mongo, login_manager, bcrypt, csrf
from app.models.user_model import User
from app.repositories.user_repository import UserRepository


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    mongo.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "info"

    @login_manager.user_loader
    def load_user(user_id):
        user_data = UserRepository.find_by_id(user_id)
        return User(user_data) if user_data else None

    from app.auth.routes import auth_bp
    from app.inventory.routes import inventory_bp
    from app.categories.routes import categories_bp
    from app.suppliers.routes import suppliers_bp
    from app.reports.routes import reports_bp
    from app.users.routes import users_bp
    from app.settings.routes import settings_bp
    from app.notifications.routes import notifications_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(inventory_bp)
    app.register_blueprint(categories_bp)
    app.register_blueprint(suppliers_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(settings_bp)
    app.register_blueprint(notifications_bp)

    @app.route("/")
    def index():
        return redirect(url_for("inventory.dashboard"))

    return app
