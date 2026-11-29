"""Represent a car with fuel and an odometer."""


class Car:
    """Represent a car with a name, fuel and an odometer."""

    def __init__(self, name="", fuel=0):
        """Initialise a car with the given name and fuel."""
        self.name = name
        self.fuel = fuel
        self._odometer = 0

    def add_fuel(self, amount):
        """Add fuel to the car."""
        self.fuel += amount

    def drive(self, distance):
        """Drive as far as the fuel allows and return the distance driven."""
        if distance > self.fuel:
            distance = self.fuel
            self.fuel = 0
        else:
            self.fuel -= distance
        self._odometer += distance
        return distance

    def __str__(self):
        """Return a description of the car."""
        return f"{self.name}, fuel={self.fuel}, odometer={self._odometer}"