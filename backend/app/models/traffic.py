from sqlalchemy import Column, Integer, Float, DateTime, String
from app.core.database import Base


class TrafficRecord(Base):
    __tablename__ = "traffic_records"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, index=True, nullable=False)
    vehicle_count = Column(Integer, nullable=False)
    average_speed = Column(Float, nullable=False)
    congestion_level = Column(Float, nullable=False)
    road_segment = Column(String(50), default="main_road")
    source = Column(String(20), default="simulated")
