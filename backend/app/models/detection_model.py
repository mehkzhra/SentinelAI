from sqlalchemy import Column, Integer, String, DateTime
from app.database.db import Base
from datetime import datetime


class Detection(Base):
    __tablename__ = "detections"

    id = Column(Integer, primary_key=True, index=True)
    image_path = Column(String, nullable=False)
    threat_level = Column(String, nullable=False)
    detected_objects = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)