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


from flask import Flask, request, jsonify
from weather_api import get_weather
from storage import save_data, load_data

app = Flask(__name__)

@app.route("/")
def home():
    return "Weather API fonctionne"

@app.route("/weather", methods=["GET"])
def weather():
    ville = request.args.get("ville")
    data = get_weather(ville)
    return jsonify(data)

@app.route("/save", methods=["POST"])
def save():
    data = request.json
    historique = load_data()
    historique.append(data)
    save_data(historique)
    return {"message": "Sauvegardé"}

@app.route("/history", methods=["GET"])
def history():
    return jsonify(load_data())

if __name__ == "__main__":
    app.run(debug=True)