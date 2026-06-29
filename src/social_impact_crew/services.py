import requests


REQUEST_TIMEOUT = 15


def get_coordinates(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name": city.strip(),
        "count": 5,
    }

    response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    data = response.json()

    if "results" not in data:
        return None

    location = data["results"][0]

    return {
        "city": location.get("name", city.strip().title()),
        "country": location.get("country"),
        "latitude": location["latitude"],
        "longitude": location["longitude"],
    }


def get_weather(latitude, longitude):
    url = (
        "https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}"
        f"&longitude={longitude}"
        "&current=temperature_2m,"
        "relative_humidity_2m,"
        "apparent_temperature,"
        "wind_speed_10m,"
        "weather_code"
    )

    response = requests.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    data = response.json()
    current = data["current"]

    return {
        "temperature": current["temperature_2m"],
        "feels_like": current["apparent_temperature"],
        "humidity": current["relative_humidity_2m"],
        "wind_speed": current["wind_speed_10m"],
        "weather_code": current["weather_code"],
    }


def get_pollution(latitude, longitude):
    url = (
        "https://air-quality-api.open-meteo.com/v1/air-quality?"
        f"latitude={latitude}"
        f"&longitude={longitude}"
        "&current=european_aqi,pm10,pm2_5,nitrogen_dioxide,ozone"
    )

    response = requests.get(url, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    data = response.json()
    current = data["current"]

    return {
        "aqi": current["european_aqi"],
        "pm10": current["pm10"],
        "pm25": current["pm2_5"],
        "no2": current["nitrogen_dioxide"],
        "o3": current["ozone"],
    }


def get_weather_condition(code):
    weather_codes = {
        0: "Clear Sky",
        1: "Mainly Clear",
        2: "Partly Cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing Rime Fog",
        51: "Light Drizzle",
        53: "Moderate Drizzle",
        55: "Dense Drizzle",
        61: "Slight Rain",
        63: "Moderate Rain",
        65: "Heavy Rain",
        71: "Slight Snow",
        73: "Moderate Snow",
        75: "Heavy Snow",
        80: "Rain Showers",
        81: "Heavy Rain Showers",
        82: "Violent Rain Showers",
        95: "Thunderstorm",
    }

    return weather_codes.get(code, "Unknown Weather")


def format_weather_report(weather):
    return f"""
WEATHER REPORT
------------------------------
Temperature : {weather['temperature']} C
Feels Like  : {weather['feels_like']} C
Humidity    : {weather['humidity']}%
Wind Speed  : {weather['wind_speed']} km/h
Condition   : {get_weather_condition(weather['weather_code'])}
"""


def format_pollution_report(pollution):
    return f"""
POLLUTION REPORT
------------------------------
AQI    : {pollution['aqi']}
PM2.5  : {pollution['pm25']} ug/m3
PM10   : {pollution['pm10']} ug/m3
NO2    : {pollution['no2']} ug/m3
Ozone  : {pollution['o3']} ug/m3
"""

