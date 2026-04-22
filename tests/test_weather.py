import unittest
from models import Weather

class TestWeather(unittest.TestCase):

    def test_weather_creation(self):
        fake_data = {
            "name": "Paris",
            "main": {
                "temp": 20,
                "humidity": 50
            },
            "weather": [
                {"description": "ciel clair"}
            ]
        }

        weather = Weather(fake_data)

        self.assertEqual(weather.city, "Paris")
        self.assertEqual(weather.temperature, 20)
        self.assertEqual(weather.humidity, 50)


if __name__ == "__main__":
    unittest.main()
