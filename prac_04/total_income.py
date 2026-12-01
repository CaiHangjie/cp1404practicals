"""Read monthly incomes and display cumulative totals."""


def main():
    """Collect monthly incomes and display their report."""
    incomes = []
    number_of_months = int(input("How many months? "))
    for month in range(1, number_of_months + 1):
        income = float(input(f"Enter income for month {month}: "))
        incomes.append(income)
    print_report(incomes)


def print_report(incomes):
    """Display each month's income and cumulative total."""
    print("\nIncome Report\n-------------")
    total = 0
    for month, income in enumerate(incomes, 1):
        total += income
        print(f"Month {month:2} - Income: ${income:10.2f} "
              f"Total: ${total:10.2f}")


main()
