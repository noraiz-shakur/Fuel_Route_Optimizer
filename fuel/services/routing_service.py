import os
import requests


ORS_KEY = os.getenv("ORS_API_KEY")


class RoutingService:

    BASE_URL = (
        "https://api.openrouteservice.org"
    )

    @staticmethod
    def get_route(start, finish):

        url = (
            f"{RoutingService.BASE_URL}"
            "/v2/directions/driving-car"
        )

        headers = {
            "Authorization": ORS_KEY,
            "Content-Type": "application/json"
        }

        payload = {
            "coordinates": [
                start,
                finish
            ]
        }

        response = requests.post(
            url,
            json=payload,
            headers=headers
        )

        return response.json()