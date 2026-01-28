from flask import Blueprint, request, jsonify, current_app
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.models.user import User
from app.extensions import limiter

auth_bp = Blueprint('auth', __name__)

# ---------------------------------------------------------
# 1. SIGNUP
# ---------------------------------------------------------
@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    
    # Basic Validation
    if not data or not data.get('email') or not data.get('password') or not data.get('name'):
        return jsonify({"error": "Missing required fields"}), 400

    # Create User (hashing happens inside the model)
    user_id = User.create_user(data['name'], data['email'], data['password'])
    
    if not user_id:
        return jsonify({"error": "User already exists"}), 409
        
    return jsonify({"message": "User created successfully", "user_id": user_id}), 201

# ---------------------------------------------------------
# 2. LOGIN (With Rate Limiting)
# ---------------------------------------------------------
@auth_bp.route('/login', methods=['POST'])
@limiter.limit("5 per minute")  # BONUS: Rate Limiting
def login():
    data = request.get_json()
    
    if not data or not data.get('email') or not data.get('password'):
        return jsonify({"error": "Missing email or password"}), 400

    # Verify Password
    user = User.verify_password(data['email'], data['password'])
    
    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    # Generate JWT Token
    # identity stores the user ID string so we can fetch data later
    access_token = create_access_token(identity=str(user['_id']))

    current_app.logger.info(f"User Logged In: {user['email']}")
    
    return jsonify({
        "message": "Login successful",
        "token": access_token,
        "user": {
            "name": user['name'],
            "email": user['email']
        }
    }), 200

# ---------------------------------------------------------
# 3. ME (Protected Route)
# ---------------------------------------------------------
@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def me():
    current_user_id = get_jwt_identity()
    user = User.get_by_id(current_user_id)
    
    if not user:
        return jsonify({"error": "User not found"}), 404
        
    return jsonify({
        "id": str(user['_id']),
        "name": user['name'],
        "email": user['email']
    }), 200

# ---------------------------------------------------------
# 4. LOGOUT
# ---------------------------------------------------------
@auth_bp.route('/logout', methods=['POST'])
def logout():
    # Since we use stateless JWTs, the client simply discards the token.
    # We return 200 to satisfy the API contract.
    return jsonify({"message": "Logged out successfully"}), 200