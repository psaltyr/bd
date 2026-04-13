import csv
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, WeatherData

DATABASE_URI = 'postgresql://postgres:postgres@localhost:5432/weather_db'

engine = create_engine(DATABASE_URI)

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

def load_data(file_path):
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        count = 0
        
        for row in reader:
            try:
                dt = datetime.strptime(row['last_updated'], '%Y-%m-%d %H:%M')
            except ValueError:
                dt = datetime.strptime(row['last_updated'], '%Y-%m-%d %H:%M:%S')

            record = WeatherData(
                country=row['country'],
                last_updated=dt,
                sunrise=row['sunrise'],
                wind_degree=int(row['wind_degree']),
                wind_kph=float(row['wind_kph']),
                wind_direction=row['wind_direction'],
                precip_mm=float(row['precip_mm']),
                humidity=int(row['humidity']),
                cloud=int(row['cloud']),
                condition_text=row['condition_text']
            )
            
            session.add(record)
            count += 1

        session.commit()

if __name__ == "__main__":
    load_data('GlobalWeatherRepository.csv')