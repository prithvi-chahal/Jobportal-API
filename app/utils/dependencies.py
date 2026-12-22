from fastapi import HTTPException, Depends
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from app.database import getdb
from app.config import settings
from app.models.user import User
from app.utils.OAuth import oauth2_scheme



SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM


def current_user(token: str = Depends(oauth2_scheme), db:Session = Depends(getdb)):

    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=ALGORITHM)

        user_id = payload.get("sub")

        if user_id is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception


    user = db.query(User).filter(User.id == int(user_id)).first()

    if user is None:
        raise credentials_exception

    return user




def require_roles(*allowed_roles:str):

    def role_checker(current_user: User = Depends(current_user)):

        if current_user.role not in allowed_roles:
            raise HTTPException(status_code= 403, detail="You don't have permission to perform this action")


        return current_user


    return role_checker



