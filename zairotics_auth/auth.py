import jwt
import bcrypt
import datetime

# Secret Key
SECRET_KEY = "zairotics_secret_key"


# JWT Token Generate
def generate_token(user_id, expires_minutes=30):
    payload = {
        "user_id": user_id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=expires_minutes)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token


# JWT Token Verify
def verify_token(token):
    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return {
            "status": "valid",
            "data": decoded
        }
    except jwt.ExpiredSignatureError:
        return {
            "status": "error",
            "message": "Token expired"
        }
    except jwt.InvalidTokenError:
        return {
            "status": "error",
            "message": "Invalid token"
        }


# Password Hashing
def hash_password(password):
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt)
    return hashed


# Password Check
def check_password(password, hashed_password):
    return bcrypt.checkpw(password.encode(), hashed_password)