"""Test silver service taxi fares."""

from math import isclose

from prac_09.silver_service_taxi import SilverServiceTaxi


def main():
    """Check the kilometre rate, flagfall and fare for a new trip."""
    hummer = SilverServiceTaxi("Hummer", 200, 4.0)
    assert isclose(hummer.price_per_km, 4.92)
    print(hummer)

    limo = SilverServiceTaxi("Limo", 100, 2.0)
    limo.drive(10)
    limo.drive(8)
    fare = limo.get_fare()
    assert isclose(fare, 48.80)
    print(f"18 km fare: ${fare:.2f}")

    limo.start_fare()
    limo.drive(1)
    fare = limo.get_fare()
    assert isclose(fare, 7.00)
    print(f"New 1 km fare: ${fare:.2f}")


if __name__ == "__main__":
    main()