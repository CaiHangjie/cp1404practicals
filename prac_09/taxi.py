"""Represent a taxi that charges a fare per kilometre."""

from prac_09.car import Car


class Taxi(Car):
    """Specialised version of a Car that includes fare costs."""

    price_per_km = 1.23

    def __init__(self, name, fuel):
        """Initialise a taxi with a name and fuel."""
        super().__init__(name, fuel)
        self.current_fare_distance = 0

    def __str__(self):
        """Return the car details and the current fare distance."""
        return (f"{super().__str__()}, {self.current_fare_distance}km on current fare, "
                f"${self.price_per_km:.2f}/km")

    def get_fare(self):
        """Return the current fare rounded to the nearest 10 cents."""
        return round(self.price_per_km * self.current_fare_distance, 1)

    def start_fare(self):
        """Start a new fare by resetting the trip distance."""
        self.current_fare_distance = 0

    def drive(self, distance):
        """Drive the taxi and add the actual distance to the current fare."""
        distance_driven = super().drive(distance)
        self.current_fare_distance += distance_driven
        return distance_driven