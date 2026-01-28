from app.extensions import mongo
from datetime import datetime
from bson import ObjectId

class Analytics:
    @staticmethod
    def log_view(user_id, video_id):
        mongo.db.watch_history.insert_one({
            "user_id": ObjectId(user_id),
            "video_id": ObjectId(video_id),
            "watched_at": datetime.utcnow()
        })