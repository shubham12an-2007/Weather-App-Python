from dotenv import load_dotenv
import requests
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_current_weather(city):
    if not city:
        return {"error": "City name is required"}

    params = {"q": city, "appid": API_KEY, "units": "metric"}

    try:
        response = requests.get(BASE_URL, params=params, timeout=5)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.HTTPError:
        return {"error": "City not found"}
    except requests.exceptions.RequestException:
        return {"error": "Weather service unavailable"}
