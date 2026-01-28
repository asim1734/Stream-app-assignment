from flask_pymongo import PyMongo
from flask_jwt_extended import JWTManager
from flask_bcrypt import Bcrypt
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

mongo = PyMongo()
jwt = JWTManager()
bcrypt = Bcrypt()
# Rate Limiter (Bonus: Limits requests by IP address)
limiter = Limiter(key_func=get_remote_address)