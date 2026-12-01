"""Summarise five numbers and check an authorised username."""

NUMBER_OF_NUMBERS = 5


def main():
    """Display number statistics and check access for a username."""
    numbers = get_numbers()
    display_statistics(numbers)

    usernames = [
        "jimbo", "giltson98", "derekf", "WhatSup", "NicolEye", "swei45",
        "BaseInterpreterInterface", "BaseStdIn", "Command", "ExecState",
        "InteractiveConsole", "InterpreterInterface", "StartServer", "bob"
    ]
    username = input("Username: ")
    if username in usernames:
        print("Access granted")
    else:
        print("Access denied")


def get_numbers():
    """Get five numbers and return them as a list."""
    numbers = []
    for _ in range(NUMBER_OF_NUMBERS):
        number = int(input("Number: "))
        numbers.append(number)
    return numbers


def display_statistics(numbers):
    """Display the first, last, smallest, largest, and average number."""
    print(f"The first number is {numbers[0]}")
    print(f"The last number is {numbers[-1]}")
    print(f"The smallest number is {min(numbers)}")
    print(f"The largest number is {max(numbers)}")
    print(f"The average of the numbers is {sum(numbers) / len(numbers)}")


main()
