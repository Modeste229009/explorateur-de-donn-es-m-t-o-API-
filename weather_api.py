import requests
from config import API_KEY, BASE_URL

class WeatherAPI:
    def __init__(self, city):
        self.city = city

    def fetch_data(self):
        params = {
            "q": self.city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(BASE_URL, params=params)

        if response.status_code == 200:
            return response.json()
        else:
            raise Exception("Erreur API :", response.status_code)