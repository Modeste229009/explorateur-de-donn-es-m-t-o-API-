from weather_api import WeatherAPI
from models import Weather

def main():
    city = input("Entre une ville : ")

    try:
        api = WeatherAPI(city)
        data = api.fetch_data()

        weather = Weather(data)
        print(weather)

    except Exception as e:
        print("Erreur :", e)


if __name__ == "__main__":
    main()