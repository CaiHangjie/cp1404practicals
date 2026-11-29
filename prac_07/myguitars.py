"""Read, display, add and save guitars."""

import csv

from guitar import Guitar

FILENAME = "guitars.csv"


def main():
    """Display the collection, then add and save guitars."""
    guitars = load_guitars(FILENAME)

    print("Guitars in file order:")
    display_guitars(guitars)

    guitars.sort()
    print("Guitars from oldest to newest:")
    display_guitars(guitars)

    add_new_guitars(guitars)
    save_guitars(FILENAME, guitars)


def load_guitars(filename):
    """Read one Guitar object per CSV row."""
    guitars = []
    with open(filename, encoding="utf-8", newline="") as source:
        for name, year, cost in csv.reader(source):
            guitars.append(Guitar(name.strip(), int(year), float(cost)))
    return guitars


def display_guitars(guitars):
    """Display each guitar on its own line."""
    for guitar in guitars:
        print(guitar)


def add_new_guitars(guitars):
    """Add guitars until the user enters a blank name."""
    name = input("Name: ").strip()
    while name:
        year = int(input("Year: "))
        cost = float(input("Cost: $"))
        guitar = Guitar(name, year, cost)
        guitars.append(guitar)
        print(f"{guitar} added.")
        name = input("Name: ").strip()


def save_guitars(filename, guitars):
    """Write all guitars to the CSV file."""
    with open(filename, "w", encoding="utf-8", newline="") as destination:
        writer = csv.writer(destination)
        for guitar in guitars:
            writer.writerow([guitar.name, guitar.year, guitar.cost])


if __name__ == "__main__":
    main()
