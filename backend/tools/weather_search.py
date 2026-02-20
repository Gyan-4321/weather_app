import os
import requests
from dotenv import load_dotenv
import re

load_dotenv(dotenv_path="C:/DevOps/weather-ai-agent/.env")

API_KEY = os.getenv("OPENWEATHER_API_KEY")


def extract_city(query: str):
    query = query.lower()

    # Remove keywords
    keywords = ["weather", "temperature", "forecast", "in", "city", "of", "please", "tell me"]
    for word in keywords:
        query = query.replace(word, "")

    city = query.strip()
    return city


def get_weather(query: str):
    city = extract_city(query)

    if not city:
        return {"error": "Please specify a city in India. Example: Weather in Mumbai"}

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": f"{city},IN",
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        if data.get("cod") != 200:
            return {"error": f"Could not find weather for {city}"}

        temperature = round(data["main"]["temp"], 1)
        feels_like = round(data["main"]["feels_like"], 1)
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"].capitalize()
        wind_speed = data["wind"]["speed"]

        return {
            "city": city.title(),
            "temperature": temperature,
            "feels_like": feels_like,
            "humidity": humidity,
            "condition": description,
            "wind_speed": wind_speed
        }

    except Exception as e:
        return {"error": f"Error fetching weather data: {str(e)}"}
