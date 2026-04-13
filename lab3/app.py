from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
from models import WeatherData
import sys
from datetime import datetime


DATABASE_URI = 'postgresql://postgres:postgres@localhost:5432/weather_db'
engine = create_engine(DATABASE_URI)
Session = sessionmaker(bind=engine)
session = Session()


def get_strict_input(prompt, valid_options):
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_options:
            return choice
        print(f"Будь ласка, введіть тільки: {', '.join(valid_options)}.")


def get_valid_date(prompt):
    while True:
        date_input = input(prompt).strip()
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
            return date_input
        except ValueError:
            print("Невірний формат дати. Використовуйте формат РРРР-ММ-ДД.")


def get_valid_country():
    while True:
        country_input = input("\nВведіть назву країни: ").strip()

        country_exists = session.query(WeatherData).filter(
            WeatherData.country.ilike(country_input)
        ).first()

        if country_exists:
            print(f"Країну {country_input} знайдено.")
            return country_input
        else:
            print("Такої країни немає у базі. Спробуйте ще раз.")


def run_app():
    print("\n" + "="*50)
    print("      СИСТЕМА МОНІТОРИНГУ ПОГОДИ")
    print("="*50)

    while True:

        country_input = get_valid_country()

        while True:

            date_input = get_valid_date(
                f"Введіть дату для {country_input} (РРРР-ММ-ДД): "
            )

            record = session.query(WeatherData).filter(
                WeatherData.country.ilike(country_input),
                func.date(WeatherData.last_updated) == date_input
            ).first()

            if record:
                break
            else:
                print(f"Для {country_input} на дату {date_input} записів немає.")
                choice = get_strict_input(
                    "Спробувати іншу дату? (y/n): ", ['y', 'n']
                )
                if choice == 'n':
                    record = None
                    break

        if not record:
            continue

        precip = record.precipitations

        if not precip:
            print("Дані про опади відсутні.")
            continue

        print("\n" + "-"*50)
        print(f"ЗВІТ: {record.country.upper()} | {date_input}")
        print("-"*50)
        print(f"  Схід сонця:         {record.sunrise}")
        print(f"  Швидкість вітру:    {record.wind_kph} км/год")
        print(f"  Напрямок вітру:     {record.wind_direction} ({record.wind_degree}°)")
        print(f"  Стан неба:          {precip.condition_text}")
        print(f"  Хмарність:          {precip.cloud}%")
        print(f"  Вологість:          {precip.humidity}%")
        print(f"  Кількість опадів:   {precip.precip_mm} мм")
        print("-"*50)

        if precip.is_good_to_go:
            print("РЕКОМЕНДАЦІЯ: Можна йти гуляти.")
        else:
            print("РЕКОМЕНДАЦІЯ: Краще залишитися вдома.")

        print("-"*50)

        again = get_strict_input(
            "\nБажаєте виконати новий пошук? (y/n): ", ['y', 'n']
        )

        if again == 'n':
            print("\nПрограму завершено. Гарного дня!")
            break


if __name__ == "__main__":
    try:
        run_app()
    except Exception as e:
        print(f"Критична помилка програми: {e}") 