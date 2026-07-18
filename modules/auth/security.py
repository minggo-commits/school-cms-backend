from datetime import datetime, timedelta, timezone
import jwt
from passlib.context import CryptContext
from core.config import settings

SECRET_KEY = settings.jwt_secret_key
ALGORITHM = settings.jwt_algorithm
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    
    # Gunakan timezone.utc agar sinkron dengan standar pustaka JWT
    now = datetime.now(timezone.utc)
    expire = int((now + timedelta(hours=1)).timestamp())
    
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)