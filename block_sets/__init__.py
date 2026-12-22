from flask import Flask
from .extensions import db, migrate
from .config import Config, DevelopmentConfig, TestingConfig, ProductionConfig
import os
from dotenv import load_dotenv 

load_dotenv()

config_map = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}

def create_app():
    app = Flask(__name__)

    config_name = os.getenv("FLASK_CONFIG", "development")

    config_class = config_map.get(config_name, Config)
    app.config.from_object(config_class)
    db.init_app(app)
    migrate.init_app(app, db)

    from .sets import sets_bp 

    app.register_blueprint(sets_bp)

    return app
