from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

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
    
    precipitations = relationship("Precipitation", back_populates="weather", uselist=False)

class Precipitation(Base):
    __tablename__ = 'precipitations'

    id = Column(Integer, primary_key=True, autoincrement=True)
    weather_data_id = Column(Integer, ForeignKey('weather_data.id'), nullable=False)
    
    precip_mm = Column(Float)
    humidity = Column(Integer)
    cloud = Column(Integer)
    condition_text = Column(String(255))
    
    is_good_to_go = Column(Boolean)

    weather = relationship("WeatherData", back_populates="precipitations")
    