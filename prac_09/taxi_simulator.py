"""Choose taxis, drive trips and keep a running bill."""

from math import isfinite

from prac_09.silver_service_taxi import SilverServiceTaxi
from prac_09.taxi import Taxi

MENU = "q)uit, c)hoose taxi, d)rive"


def main():
    """Run the taxi simulator."""
    taxis = [
        Taxi("Prius", 100),
        SilverServiceTaxi("Limo", 100, 2),
        SilverServiceTaxi("Hummer", 200, 4),
    ]
    current_taxi = None
    total_bill = 0.0

    print("Let's drive!")
    choice = input(f"{MENU}\n>>> ").strip().lower()
    while choice != "q":
        if choice == "c":
            current_taxi = choose_taxi(taxis, current_taxi)
        elif choice == "d":
            if current_taxi is None:
                print("You need to choose a taxi before you can drive")
            else:
                total_bill += drive_taxi(current_taxi)
        else:
            print("Invalid option")

        print(f"Bill to date: ${total_bill:.2f}")
        choice = input(f"{MENU}\n>>> ").strip().lower()

    print(f"Total trip cost: ${total_bill:.2f}")
    print("Taxis are now:")
    display_taxis(taxis)


def display_taxis(taxis):
    """Display the taxis with their selection numbers."""
    for index, taxi in enumerate(taxis):
        print(f"{index} - {taxi}")


def choose_taxi(taxis, current_taxi):
    """Select a taxi, keeping the current one if the choice is invalid."""
    print("Taxis available:")
    display_taxis(taxis)
    try:
        index = int(input("Choose taxi: "))
    except ValueError:
        index = -1

    if 0 <= index < len(taxis):
        return taxis[index]
    print("Invalid taxi choice")
    return current_taxi


def drive_taxi(taxi):
    """Drive one trip and return its fare."""
    try:
        distance = float(input("Drive how far? "))
    except ValueError:
        print("Invalid distance")
        return 0.0

    if not isfinite(distance) or distance <= 0:
        print("Invalid distance")
        return 0.0

    taxi.start_fare()
    taxi.drive(distance)
    fare = taxi.get_fare()
    print(f"Your {taxi.name} trip cost you ${fare:.2f}")
    return fare


if __name__ == "__main__":
    main()