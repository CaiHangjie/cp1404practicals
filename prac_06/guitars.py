"""
CP1404 Practical 06 - Enter and display a collection of guitars..
Estimate:35mins
Start time:19:48
Actual:30mins
"""

from  guitar import Guitar

def main():
    """Read guitars until the user enters a blank name, then display them."""
    guitars = []
    print("My guitars!")
    name = input("Name: ").strip()

    while name:
        year = int(input("Year:"))
        cost = float(input("Cost:$"))
        guitar = Guitar(name, year, cost)
        guitars.append(guitar)
        print(f"{guitar} added.")
        name = input("name: ").strip()

    print("These are my guitars:")
    for number, guitar in enumerate(guitars, 1):
        vintage_label = " (vintage)" if guitar.is_vintage() else ""
        print(f"Guitar {number}: {guitar.name:>20} ({guitar.year}), "
              f"worth ${guitar.cost:10,.2f}{vintage_label}")


main()