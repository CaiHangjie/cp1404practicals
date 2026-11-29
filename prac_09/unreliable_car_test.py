"""Test how reliability affects an UnreliableCar."""

from prac_09.unreliable_car import UnreliableCar


def main():
    """Check the two limits and try a 30% reliable car 100 times."""
    reliable_car = UnreliableCar("Always", 10, 100.0)
    assert reliable_car.drive(4) == 4

    broken_car = UnreliableCar("Never", 10, 0.0)
    assert broken_car.drive(4) == 0
    assert broken_car.fuel == 10

    attempts = 100
    sometimes_car = UnreliableCar("Sometimes", attempts, 30.0)
    successes = 0
    for _ in range(attempts):
        if sometimes_car.drive(1) == 1:
            successes += 1

    print(f"30% reliable car: {successes} successful drives out of {attempts}.")


if __name__ == "__main__":
    main()