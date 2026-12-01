"""Test string functions and Car with assert and doctest."""

import doctest

from prac_06.car import Car


def repeat_string(s, n):
    """Repeat string s, n times, with spaces in between."""
    return " ".join([s] * n)


def is_long_word(word, length=5):
    """Determine if the word is as long or longer than the length passed in.

    >>> is_long_word("not")
    False
    >>> is_long_word("supercalifrag")
    True
    >>> is_long_word("Python", 6)
    True
    """
    return len(word) >= length


def format_sentence(phrase):
    """Capitalise the first character and end with one full stop.

    >>> format_sentence("hello")
    'Hello.'
    >>> format_sentence("It is an ex parrot.")
    'It is an ex parrot.'
    >>> format_sentence("i like Python...")
    'I like Python.'
    """
    phrase = phrase.strip().rstrip(".!?")
    return phrase[:1].upper() + phrase[1:] + "."


def run_tests():
    """Check repeated strings, the starting odometer and fuel."""
    assert repeat_string("Python", 1) == "Python"
    assert repeat_string("hi", 2) == "hi hi"

    car = Car()
    assert car._odometer == 0, "Car does not set odometer correctly"
    assert car.fuel == 0

    car = Car(fuel=10)
    assert car.fuel == 10


if __name__ == "__main__":
    run_tests()
    doctest.testmod()