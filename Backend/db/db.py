from sqlalchemy.orm.session import Session
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy import create_engine
from dotenv import load_dotenv
import os

load_dotenv()
class Base(DeclarativeBase):
    pass

engine = create_engine(os.getenv('DATABASE_URL'))
SessionLocal = sessionmaker(engine, autoflush=False, )

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()