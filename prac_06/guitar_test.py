"""
CP1404 Practical 06 - Test guitar ages and vintage status..
Estimate:35min
Start time:19:38
Actual:30mins
"""


from datetime import date
from guitar import  Guitar


def main():
    """Check guitars on both sides of the 50-year boundary."""
    current_year = date.today().year
    older = Guitar("Older Guitar", current_year - 50, 800)
    newer = Guitar("New Guitar", current_year - 49, 600)

    print(f"{older.name} get_age() - Expected 50. Got {older.get_age()}")
    print(f'{newer.name} get_age() - Expected 49. Got {newer.get_age()}')
    print(f"{older.name} is_vintage() - Expected True. Got {older.is_vintage()}")
    print(f"{newer.name} is_vintage() - Expected False. Got {newer.is_vintage()}")


main()