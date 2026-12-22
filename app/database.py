from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

DATABASE_URL = settings.DATABASE_URL

if DATABASE_URL is None:
    raise RuntimeError("DATABASE_URL must be configured")

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    bind = engine,
    autocommit = False,
    autoflush= False
)

Base = declarative_base()

def getdb():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()    