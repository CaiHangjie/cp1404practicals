"""CP1404 Practical 06 - Use the Car class."""

from prac_06.car import Car


def main():
    """Create and drive two cars."""
    my_car = Car("my car",180)
    my_car.drive(30)
    print(f"Car has fuel:{my_car.fuel}")
    print(my_car)

    limo = Car("limo",100)
    limo.add_fuel(20)
    print(limo.fuel)
    limo.drive(115)
    print(limo)


main()