from tools import get_coordinates, get_weather, get_pollution

city = input("Enter city: ")

print("Searching for:", city)

location = get_coordinates(city)

print("Location returned:", location)

if location is None:
  print("❌ City not found")
  exit()

weather = get_weather(
location["latitude"],
location["longitude"]
)

pollution = get_pollution(
location["latitude"],
location["longitude"]
)

print("\n==============================")
print("      CITY REPORT")
print("==============================")

print(f"City: {city}")
print(f"Latitude: {location['latitude']}")
print(f"Longitude: {location['longitude']}")

print("\n----- WEATHER REPORT -----")
print(f"Temperature: {weather['temperature']} °C")
print(f"Humidity: {weather['humidity']} %")

print("\n----- POLLUTION REPORT -----")
print(f"PM2.5: {pollution['pm25']} μg/m³")
print(f"PM10: {pollution['pm10']} μg/m³")
print(f"NO2: {pollution['no2']} μg/m³")
print(f"O3: {pollution['o3']} μg/m³")
