from bcrypt import hashpw, checkpw
import bcrypt
def hash_password(password: str) -> str:
    return hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def verify_password(password: str, hashed_password: str) -> bool:
    return checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))