from datetime import datetime,timedelta,timezone
import time
from jose import jwt
from app.config import settings


SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_TIME = 30


def create_token(data:dict):
    to_encode = data.copy()

    expire_time = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_TIME)

    to_encode.update({"exp" : expire_time})

    token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return token