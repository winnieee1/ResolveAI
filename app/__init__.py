
from flask import Flask, redirect, url_for
from flask_login import LoginManager
from sqlalchemy import text

from config import Config
from app.models import db, User

from app.routes.auth import auth
from app.routes.dashboard import dashboard
from app.routes.tickets import tickets


login_manager = LoginManager()


def create_app(test_config=None):

    app = Flask(__name__)

    # Load default configuration
    app.config.from_object(Config)

    # Override configuration when testing
    if test_config:
        app.config.update(test_config)

    # Initialize database
    db.init_app(app)

    # Initialize login manager
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # Register blueprints
    app.register_blueprint(auth)
    app.register_blueprint(dashboard)
    app.register_blueprint(tickets)

    @app.route("/")
    def home():
        return redirect(url_for("auth.login"))

    @app.route("/health")
    def health():
        try:
            db.session.execute(text("SELECT 1"))

            return {
                "status": "healthy",
                "database": "connected"
            }

        except Exception:
            db.session.rollback()

            return {
                "status": "unhealthy",
                "database": "disconnected"
            }, 500

    return app
