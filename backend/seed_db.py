from app import create_app
from app.extensions import mongo
from app.models.video import Video
from datetime import datetime

app = create_app()

with app.app_context():
    # 1. Clear existing videos to avoid duplicates
    mongo.db.videos.delete_many({})
    
    # 2. Insert 2 Videos
    # We use real YouTube IDs (Rick Roll & Tech Talk) for testing
    videos = [
        {
            "title": "How Startups Fail",
            "description": "Lessons from real founders on why companies crash.",
            "youtube_id": "b2F-DItXtZs", # Example ID
            "thumbnail_url": "https://img.youtube.com/vi/b2F-DItXtZs/hqdefault.jpg",
            "is_active": True,
            "created_at": datetime.utcnow()
        },
        {
            "title": "The Art of Code",
            "description": "An amazing talk about programming as an art form.",
            "youtube_id": "6avJHaC3C2U", # Example ID
            "thumbnail_url": "https://img.youtube.com/vi/6avJHaC3C2U/hqdefault.jpg",
            "is_active": True,
            "created_at": datetime.utcnow()
        }
    ]
    
    mongo.db.videos.insert_many(videos)
    print("✅ Database seeded with 2 videos!")