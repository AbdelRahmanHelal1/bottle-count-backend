from datetime import datetime
from sqlalchemy import Column, DateTime, Float, Integer, String
from app.database.connection import Base


class CountResult(Base):
    __tablename__ = "count_results"
    id = Column(Integer, primary_key=True)
    video_name = Column(String, nullable=False)
    bottle_count = Column(Integer, nullable=False)
    rate_per_minute = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)