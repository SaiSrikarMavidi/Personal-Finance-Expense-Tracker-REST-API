from jose import jwt, JWTError
from datetime import datetime, timedelta
from passlib.context import CryptContext
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from config import SECRET_KEY, ALGORITHM

pwd_context = CryptContext(schemes=["bcrypt"])

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def hash_password(password: str):
    password = password[:72]   # fix bcrypt limit
    return pwd_context.hash(password)

def verify_password(p, h):
    p = p[:72]
    return pwd_context.verify(p, h)

def create_token(data: dict):
    data.update({"exp": datetime.utcnow() + timedelta(minutes=60)})
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload.get("sub")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
    
def require_admin(user: str = Depends(get_current_user)):
    # For now simple logic
    if user != "admin":
        raise HTTPException(status_code=403, detail="Admin only")
    return user    