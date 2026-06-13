import requests
from dotenv import load_dotenv
import os

load_dotenv()

ORS_KEY = os.getenv("ORS_API_KEY")

print("ORS KEY:", ORS_KEY)


class GeocodingService:

    @staticmethod
    def get_coordinates(location):

        url = (
            "https://api.openrouteservice.org"
            "/geocode/search"
        )

        params = {
            "api_key": ORS_KEY,
            "text": location
        }

        response = requests.get(
            url,
            params=params
        )

        print("STATUS CODE:", response.status_code)
        print("RESPONSE:", response.text)

        data = response.json()

        coordinates = (
            data["features"][0]
            ["geometry"]["coordinates"]
        )

        return coordinates