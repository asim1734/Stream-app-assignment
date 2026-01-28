import logging
from logging.handlers import RotatingFileHandler
import os
from flask import Flask
from .config import Config
from .extensions import mongo, jwt, bcrypt, limiter

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize Extensions
    mongo.init_app(app)
    jwt.init_app(app)
    bcrypt.init_app(app)
    limiter.init_app(app)

    # Register Blueprints
    from .routes.auth import auth_bp
    from .routes.video import video_bp
    
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(video_bp, url_prefix="/")

    # ------------------------------------------------
    # ✅ BONUS: Professional Logging Configuration
    # ------------------------------------------------
    # Create logs directory if it doesn't exist
    if not os.path.exists('logs'):
        os.mkdir('logs')
        
    # Rotate log files so they don't grow infinitely
    file_handler = RotatingFileHandler('logs/video_app.log', maxBytes=10240, backupCount=10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    
    # Add handler to app logger
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
    app.logger.info('🚀 Video App Startup')

    return app