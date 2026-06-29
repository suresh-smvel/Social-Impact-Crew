import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from social_impact_crew.services import get_coordinates, get_pollution, get_weather


def main():
    city = input("Enter city: ")
    print("Searching for:", city)

    location = get_coordinates(city)
    print("Location returned:", location)

    if location is None:
        print("City not found")
        return 1

    weather = get_weather(location["latitude"], location["longitude"])
    pollution = get_pollution(location["latitude"], location["longitude"])

    print("\n==============================")
    print("      CITY REPORT")
    print("==============================")
    print(f"City: {location['city']}")
    print(f"Latitude: {location['latitude']}")
    print(f"Longitude: {location['longitude']}")

    print("\n----- WEATHER REPORT -----")
    print(f"Temperature: {weather['temperature']} C")
    print(f"Humidity: {weather['humidity']} %")

    print("\n----- POLLUTION REPORT -----")
    print(f"PM2.5: {pollution['pm25']} ug/m3")
    print(f"PM10: {pollution['pm10']} ug/m3")
    print(f"NO2: {pollution['no2']} ug/m3")
    print(f"O3: {pollution['o3']} ug/m3")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
