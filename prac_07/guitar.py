from datetime import date

VINTAGE_AGE = 50


class Guitar:
        """Represent a guitar with a name, year and cost."""

        def __init__(self, name="", year=0, cost=0):
            self.name = name
            self.year = year
            self.cost = cost
        def __str__(self):
            return f"{self.name} ({self.year}) : ${self.cost:,.2f}"

        def get_age(self):
            return date.today().year - self.year

        def is_vintage(self):
            return self.get_age() >= VINTAGE_AGE

        def __lt__(self, other):
            """Compare guitars by year."""
            return self.year < other.year