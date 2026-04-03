from database import SessionLocal
from models import User
from auth import hash_password, verify_password, create_token

def register(user):
    db = SessionLocal()

    existing = db.query(User).filter(User.name == user.name).first()
    if existing:
        return {"error": "User already exists"}

    hashed = hash_password(user.password)

    db_user = User(name=user.name,password=hashed,role=user.role)
    db.add(db_user)
    db.commit()

    return {"msg": "registered"}


def login(user):
    db = SessionLocal()
    db_user = db.query(User).filter(User.name == user.name).first()

    print("DB USER:", db_user)

    if not db_user:
        print("User not found")
        return None

    if not verify_password(user.password, db_user.password):
        print("Password mismatch")
        return None

    return create_token({"sub": user.name})