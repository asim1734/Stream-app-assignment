from app.extensions import mongo
from bson import ObjectId

class Video:
    @staticmethod
    def get_all_active(page=1, per_page=2):
        videos = mongo.db.videos
        
        pipeline = [
            {"$match": {"is_active": True}},  # Filter active first
            {"$sample": {"size": per_page}}   # Get 2 random ones
        ]
        
        cursor = videos.aggregate(pipeline)
        
        # Convert cursor to list and serialize ObjectId
        video_list = []
        for vid in cursor:
            video_list.append({
                "id": str(vid["_id"]),
                "title": vid["title"],
                "description": vid["description"],
                "thumbnail_url": vid["thumbnail_url"]
            })
            
        return video_list

    @staticmethod
    def get_by_id(video_id):
        try:
            return mongo.db.videos.find_one({"_id": ObjectId(video_id)})
        except:
            return None