from fuel.models import FuelStation


class FuelOptimizer:

    VEHICLE_RANGE = 500

    MPG = 10

    @staticmethod
    def calculate_total_fuel(distance):

        return distance / FuelOptimizer.MPG

    @staticmethod
    def find_cheapest_stops(distance):

        stop_count = int(
            distance //
            FuelOptimizer.VEHICLE_RANGE
        )

        cheapest = (
            FuelStation.objects
            .order_by("retail_price")
        )

        return cheapest[:stop_count]