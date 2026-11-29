"""Represent a car that does not always drive when asked."""

from random import random

from prac_09.car import Car


class UnreliableCar(Car):
    """A car with a percentage chance of driving on each attempt."""

    def __init__(self, name, fuel, reliability):
        """Initialise the car and its reliability percentage."""
        super().__init__(name, fuel)
        self.reliability = reliability

    def drive(self, distance):
        """Return the distance actually driven on this attempt."""
        if random() * 100 < self.reliability:
            return super().drive(distance)
        return 0