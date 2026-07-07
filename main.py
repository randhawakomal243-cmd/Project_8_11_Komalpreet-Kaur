"""
Project: Personal Budget Tracker
Author: Komalpreet Kaur
Purpose: Main program for the Personal Budget Tracker.
Date: July 2026
"""

from budget import BudgetManager
from file_manager import save_data, load_data


def display_menu():
    """Display the main menu."""

    print("\n===== Personal Budget Tracker =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. View Balance")
    print("5. Save Data")
    print("6. Load Data")
    print("7. Exit")


def main():
    """Run the budget tracker program."""

    budget = BudgetManager()
    filename = "data.json"

    while True:
        display_menu()

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            try:
                amount = float(input("Enter income amount: "))
                budget.add_income(amount)
                print("Income added successfully!")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "2":
            try:
                amount = float(input("Enter expense amount: "))
                category = input("Enter expense category: ")

                budget.add_expense(amount, category)
                print("Expense added successfully!")

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "3":
            budget.show_transactions()

        elif choice == "4":
            balance = budget.get_balance()
            print(f"\nCurrent Balance: ${balance:.2f}")

        elif choice == "5":
            save_data(budget, filename)

        elif choice == "6":
            load_data(budget, filename)

        elif choice == "7":
            print("Thank you for using Personal Budget Tracker.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()