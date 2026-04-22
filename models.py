class Weather:
    def __init__(self, data):
        self.city = data["name"]
        self.temperature = data["main"]["temp"]
        self.humidity = data["main"]["humidity"]
        self.description = data["weather"][0]["description"]

    def __str__(self):
        return (
            f"Ville: {self.city}\n"
            f"Température: {self.temperature}°C\n"
            f"Humidité: {self.humidity}%\n"
            f"Description: {self.description}"
        )