from tools import get_coordinates, get_weather

city = "Chennai"

location = get_coordinates(city)

weather = get_weather(
    location["latitude"],
    location["longitude"]
)

print("City:", location["city"])
print("Temperature:", weather["temperature"])
print("Humidity:", weather["humidity"])