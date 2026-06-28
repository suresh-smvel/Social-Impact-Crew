from tools import get_coordinates, get_weather
from tools import get_weather_condition

city = "Chennai"

location = get_coordinates(city)

weather = get_weather(
    location["latitude"],
    location["longitude"]
)


print("\n========== WEATHER REPORT ==========\n")

print(f"🌡 Temperature : {weather['temperature']}°C")
print(f"🥵 Feels Like : {weather['feels_like']}°C")
print(f"💧 Humidity   : {weather['humidity']}%")
print(f"💨 Wind Speed : {weather['wind_speed']} km/h")
print(f"☁ Condition  : {get_weather_condition(weather['weather_code'])}")