import requests
from config import WEATHER_API_KEY


def get_weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={WEATHER_API_KEY}&units=metric"

    try:

        response = requests.get(url)

        data = response.json()

        if data["cod"] != 200:

            return "City not found."

        temp = data["main"]["temp"]

        weather = data["weather"][0]["description"]

        return f"The temperature in {city} is {temp} degree Celsius with {weather}."

    except Exception:

        return "Unable to fetch weather."