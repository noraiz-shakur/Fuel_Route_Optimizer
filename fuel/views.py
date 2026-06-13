from rest_framework.views import APIView
from rest_framework.response import Response

from .serializers import RouteRequestSerializer

from .services.geocoding_service import (
    GeocodingService
)

from .services.routing_service import (
    RoutingService
)

from .services.fuel_optimizer import (
    FuelOptimizer
)


class RouteAPIView(APIView):
 
    def post(self, request):

        serializer = (
            RouteRequestSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        start = serializer.validated_data["start"]

        finish = serializer.validated_data["finish"]

        start_coords = (
            GeocodingService
            .get_coordinates(start)
        )

        finish_coords = (
            GeocodingService
            .get_coordinates(finish)
        )

        route = (
            RoutingService
            .get_route(
                start_coords,
                finish_coords
            )
        )

        distance_meters = (
            route["routes"][0]
            ["summary"]["distance"]
        )

        distance_miles = (
            distance_meters /
            1609.34
        )

        fuel_needed = (
            FuelOptimizer
            .calculate_total_fuel(
                distance_miles
            )
        )

        fuel_stops = (
            FuelOptimizer
            .find_cheapest_stops(
                distance_miles
            )
        )

        total_cost = 0

        for stop in fuel_stops:

            total_cost += (
                float(stop.retail_price)
                * 50
            )

        return Response({
            "distance_miles":
                round(distance_miles, 2),

            "fuel_required_gallons":
                round(fuel_needed, 2),

            "total_fuel_cost":
                round(total_cost, 2),

            "fuel_stops": [
                {
                    "name":
                        stop.truckstop_name,

                    "price":
                        stop.retail_price
                }
                for stop in fuel_stops
            ],

            "route":
                route
        })