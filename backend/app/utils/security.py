import jwt
import datetime
from flask import current_app

def generate_playback_token(video_id):
    """Generates a short-lived token (1 minute) specifically for one video"""
    payload = {
        "video_id": video_id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(seconds=60), # Expire in 60s
        "type": "playback"
    }
    return jwt.encode(payload, current_app.config['SECRET_KEY'], algorithm="HS256")

def verify_playback_token(token, video_id):
    """Verifies token validity and matches it to the requested video"""
    try:
        payload = jwt.decode(token, current_app.config['SECRET_KEY'], algorithms=["HS256"])
        
        # Ensure token is for the correct video
        if payload.get("video_id") != video_id:
            return False
            
        return True
    except jwt.ExpiredSignatureError:
        return False # Token expired
    except jwt.InvalidTokenError:
        return False # Invalid token