"""
CP1404 Practical 06 - Represent one guitar.
Estimate:35min
Start time:19:30
Actual:30mins
"""

from  datetime import  date


VINTAGE_AGE = 50


class Guitar:
    """Represent a guitar with a name, year and cost."""

    def __init__(self, name="", year=0, cost=0):
        """Store the guitar's details."""
        self.name = name
        self.year = year
        self.cost = cost

    def __str__(self):
        """Returnn the guitar's details with a formatted price."""
        return f"{self.name} ({self.year}) : ${self.cost:,.2f}"

    def get_age(self):
        """Returm the guitar's age in years."""
        return date.today().year - self.year

    def is_vintage(self):
        """Return Ture if the guitar is at least 50 years old."""
        return self.get_age() >= VINTAGE_AGE