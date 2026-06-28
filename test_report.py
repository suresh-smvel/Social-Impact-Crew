from tools import (
    get_coordinates,
    get_weather,
    get_pollution,
    format_weather_report,
    format_pollution_report,
)

city = "Chennai"

location = get_coordinates(city)

weather = get_weather(
    location["latitude"],
    location["longitude"]
)

pollution = get_pollution(
    location["latitude"],
    location["longitude"]
)

print("=" * 60)
print(format_weather_report(weather))

print("=" * 60)
print(format_pollution_report(pollution))
print("=" * 60)