from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core import config
# Build Engine
engine=create_engine(config.DATABASE_URL, connect_args={"check_same_thread": False})
# Create Session
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()

def get_db():
    db=SessionLocal()

    try:
        yield db

    finally:
        db.close()