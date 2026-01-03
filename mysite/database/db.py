from sqlalchemy.orm import sessionmaker, SessionTransaction
from sqlalchemy.engine import create_engine
from sqlalchemy.ext.declarative import declarative_base

FASTAPI_URL = 'postgresql://postgres:adminadmin@localhost/fast_api'
engine = create_engine(FASTAPI_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()