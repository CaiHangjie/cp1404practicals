"""Silver service taxi with a scaled kilometre rate and a flagfall."""

from prac_09.taxi import Taxi


class SilverServiceTaxi(Taxi):
    """A taxi with a luxury rate and a fixed charge per fare."""

    flagfall = 4.50

    def __init__(self, name, fuel, fanciness):
        """Initialise the taxi and set its price per kilometre."""
        super().__init__(name, fuel)
        self.fanciness = fanciness
        self.price_per_km = Taxi.price_per_km * self.fanciness

    def get_fare(self):
        """Return the distance charge plus one flagfall."""
        return super().get_fare() + self.flagfall

    def __str__(self):
        """Include the flagfall in the taxi description."""
        return f"{super().__str__()} plus flagfall of ${self.flagfall:.2f}"