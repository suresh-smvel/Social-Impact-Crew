from tools import (
    get_coordinates,
    get_pollution
)

city = "Chennai"

location = get_coordinates(city)

pollution = get_pollution(
    location["latitude"],
    location["longitude"]
)

print("\n========== POLLUTION REPORT ==========\n")

print(f"😷 AQI        : {pollution['aqi']}")
print(f"🌫 PM2.5      : {pollution['pm25']} µg/m³")
print(f"🌪 PM10       : {pollution['pm10']} µg/m³")
print(f"🟤 NO₂        : {pollution['no2']} µg/m³")
print(f"🟢 Ozone      : {pollution['o3']} µg/m³")