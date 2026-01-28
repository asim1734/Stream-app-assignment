from app.extensions import mongo, bcrypt
from datetime import datetime
from bson import ObjectId

class User:
    @staticmethod
    def create_user(name, email, password):
        users = mongo.db.users
        
        if users.find_one({"email": email}):
            return None
            
        password_hash = bcrypt.generate_password_hash(password).decode('utf-8')
        
        user_id = users.insert_one({
            "name": name,
            "email": email,
            "password_hash": password_hash,
            "created_at": datetime.utcnow()
        }).inserted_id
        
        return str(user_id)

    @staticmethod
    def verify_password(email, password):
        user = mongo.db.users.find_one({"email": email})
        if user and bcrypt.check_password_hash(user['password_hash'], password):
            return user
        return None

    @staticmethod
    def get_by_id(user_id):
        return mongo.db.users.find_one({"_id": ObjectId(user_id)})