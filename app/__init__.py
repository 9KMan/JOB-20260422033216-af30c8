from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
import os

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    app = Flask(__name__)
    app.config.from_object('app.config.Config')

    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app)

    from app.routes import restaurants, bookings, health
    app.register_blueprint(restaurants.bp)
    app.register_blueprint(bookings.bp)
    app.register_blueprint(health.bp)

    return app