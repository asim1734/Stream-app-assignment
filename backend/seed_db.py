from app import create_app
from app.extensions import mongo
from app.models.video import Video
from datetime import datetime

app = create_app()

with app.app_context():
    # 1. Clear existing videos
    mongo.db.videos.delete_many({})
    
    # 2. Insert Verified Videos (Tech & Startups)
    videos = [
        {
            "title": "Sam Altman: How to Start a Startup",
            "description": "Legendary lecture from Y Combinator regarding how to build a company.",
            "youtube_id": "CBYhVcO4Wds", 
            "thumbnail_url": "https://img.youtube.com/vi/CBYhVcO4Wds/hqdefault.jpg",
            "is_active": True,
            "created_at": datetime.utcnow()
        },
        {
            "title": "Map of Computer Science",
            "description": "A holistic view of the entire field of Computer Science.",
            "youtube_id": "SzJ46YA_RaA",
            "thumbnail_url": "https://img.youtube.com/vi/SzJ46YA_RaA/hqdefault.jpg",
            "is_active": True,
            "created_at": datetime.utcnow()
        },
        {
            "title": "What is an API?",
            "description": "Simply explained: APIs, REST, and how the internet talks.",
            "youtube_id": "GZvSYJDk-us",
            "thumbnail_url": "https://img.youtube.com/vi/GZvSYJDk-us/hqdefault.jpg",
            "is_active": True,
            "created_at": datetime.utcnow()
        },
        {
            "title": "JavaScript Event Loop",
            "description": "One of the best explanations of the JS Event Loop ever given.",
            "youtube_id": "8aGhZQkoFbQ", 
            "thumbnail_url": "https://img.youtube.com/vi/8aGhZQkoFbQ/hqdefault.jpg",
            "is_active": True,
            "created_at": datetime.utcnow()
        },
        {
            "title": "Linux in 100 Seconds",
            "description": "Quick fire overview of the Linux kernel and operating system.",
            "youtube_id": "rrB13utjYV4", 
            "thumbnail_url": "https://img.youtube.com/vi/rrB13utjYV4/hqdefault.jpg",
            "is_active": True,
            "created_at": datetime.utcnow()
        },
        {
            "title": "History of the Internet",
            "description": "Animated history of how the web was built.",
            "youtube_id": "9hIQjrMHTv4", 
            "thumbnail_url": "https://img.youtube.com/vi/9hIQjrMHTv4/hqdefault.jpg",
            "is_active": True,
            "created_at": datetime.utcnow()
        }
    ]
    
    mongo.db.videos.insert_many(videos)
    print("✅ Database re-seeded with working thumbnails!")