from passlib.context import CryptContext
from backend.database import SessionLocal, User

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(password: str, hashed: str):
    return pwd_context.verify(password, hashed)

def create_user(email: str, password: str):
    db = SessionLocal()
    user = User(email=email, password=hash_password(password))
    db.add(user)
    db.commit()
    db.close()

def authenticate_user(email: str, password: str):
    db = SessionLocal()
    user = db.query(User).filter(User.email == email).first()
    db.close()
    if user and verify_password(password, user.password):
        return True
    return False
