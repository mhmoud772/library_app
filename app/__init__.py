from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_mail import Mail
from flask_migrate import Migrate

db = SQLAlchemy()
login_manager = LoginManager()
mail = Mail()
migrate = Migrate()


def create_app():
    app = Flask(__name__)
    app.config.from_object("config.Config")

    db.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)
    migrate.init_app(app, db)

    login_manager.login_view = "auth.login"

    from .auth import auth_bp
    from .books import books_bp
    from .members import members_bp
    from .borrow import borrow_bp
    from .main import main_bp
    from .account import account_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(books_bp, url_prefix="/books")
    app.register_blueprint(members_bp, url_prefix="/members")
    app.register_blueprint(borrow_bp, url_prefix="/borrow")
    app.register_blueprint(account_bp, url_prefix="/account")
    app.register_blueprint(main_bp)

    return app
