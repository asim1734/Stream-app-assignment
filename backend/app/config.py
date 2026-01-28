import os
from datetime import timedelta

class Config:
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/video_app")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-secret-key")
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")
    
    # Token Expiry (Bonus Feature)
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)