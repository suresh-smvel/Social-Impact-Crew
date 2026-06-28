import requests

def get_pollution(latitude, longitude):

    url = "https://air-quality-api.open-meteo.com/v1/air-quality"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "pm10",
            "pm2_5",
            "nitrogen_dioxide",
            "ozone"
        ]
    }

    response = requests.get(url, params=params)

    data = response.json()

    return data


# Testing
if __name__ == "__main__":

    pollution = get_pollution(
        12.83515,
        79.70006
    )

    print(pollution)