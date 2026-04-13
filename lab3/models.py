from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class WeatherData(Base):
    __tablename__ = 'weather_data'

    id = Column(Integer, primary_key=True, autoincrement=True)
    country = Column(String(255))
    last_updated = Column(DateTime)
    sunrise = Column(String(50))
    wind_degree = Column(Integer)
    wind_kph = Column(Float)
    wind_direction = Column(String(50))
    precip_mm = Column(Float)
    humidity = Column(Integer)
    cloud = Column(Integer)
    condition_text = Column(String(255))