from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import jwt_required
from app.models.video import Video
from app.utils.security import generate_playback_token, verify_playback_token
from app.models.analytics import Analytics
from flask_jwt_extended import get_jwt_identity

video_bp = Blueprint('video', __name__)

# ---------------------------------------------------------
# 1. DASHBOARD (Secure Metadata Only)
# ---------------------------------------------------------
@video_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def dashboard():
    # Bonus: Pagination Logic
    page = request.args.get('page', 1, type=int)
    
    # Fetch videos (Model already hides youtube_id)
    videos = Video.get_all_active(page=page, per_page=2)
    
    return jsonify({
        "data": videos,
        "meta": {
            "page": page,
            "per_page": 2
        }
    }), 200

# ---------------------------------------------------------
# 2. REQUEST PLAYBACK (The Handshake)
# ---------------------------------------------------------
@video_bp.route('/video/<video_id>/token', methods=['GET'])
@jwt_required()
def get_playback_token(video_id):
    """
    Frontend calls this to get permission to play.
    Backend checks if user is allowed (e.g. valid login) and issues a short-lived token.
    """
    video = Video.get_by_id(video_id)
    if not video:
        return jsonify({"error": "Video not found"}), 404
        
    # Generate signed token
    token = generate_playback_token(str(video['_id']))

    current_app.logger.info(f"Playback Token Issued - Video: {video_id} - User: {get_jwt_identity()}")
    
    # Return the 'Stream URL' formatted with the token
    # The frontend just needs to load this URL
    return jsonify({
        "stream_url": f"{request.host_url}video/{video_id}/stream?token={token}"
    }), 200

# ---------------------------------------------------------
# 3. STREAM VIDEO (The Resolver)
# ---------------------------------------------------------
@video_bp.route('/video/<video_id>/stream', methods=['GET'])
def stream_video(video_id):
    """
    Renders the video player. 
    1. Validates the token from the query param.
    2. If valid, renders an HTML player with the YouTube ID.
    """
    token = request.args.get('token')
    
    if not token or not verify_playback_token(token, video_id):
        return "<h1>403 Forbidden: Invalid or Expired Token</h1>", 403

    # Fetch Real ID (Only allowed now)
    video = Video.get_by_id(video_id)
    if not video:
        return "Video not found", 404
        
    youtube_id = video['youtube_id']
    
    # Return HTML Wrapper (Hides ID from JSON logic)
    # This is "Option B" implemented via HTML abstraction
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <body style="margin:0;padding:0;background:black;display:flex;justify-content:center;align-items:center;height:100vh;">
        <iframe 
            width="100%" 
            height="100%" 
            src="https://www.youtube.com/embed/{youtube_id}?autoplay=1&playsinline=1" 
            frameborder="0" 
            allow="autoplay; encrypted-media" 
            allowfullscreen>
        </iframe>
    </body>
    </html>
    """
    return html_content, 200

# ---------------------------------------------------------
# 4. TRACK VIEW (Bonus Feature)
# ---------------------------------------------------------
@video_bp.route('/video/<video_id>/watch', methods=['POST'])
@jwt_required()
def track_watch(video_id):
    current_user_id = get_jwt_identity()
    
    # Log the view
    Analytics.log_view(current_user_id, video_id)
    
    return jsonify({"message": "View recorded"}), 200