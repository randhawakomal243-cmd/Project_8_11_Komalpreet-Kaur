"""
Project: Personal Budget Tracker
Author: Komalpreet Kaur
Purpose: This file contains the BudgetManager class used to manage income and expenses.
Date: July 07,2026
"""

from transaction import Income, Expense


class BudgetManager:
    """Manages all budget transactions."""

    def __init__(self):
        """Create an empty list of transactions."""
        self.transactions = []

    def add_income(self, amount):
        """Add a new income transaction."""
        income = Income(amount)
        self.transactions.append(income)

    def add_expense(self, amount, category):
        """Add a new expense transaction."""
        expense = Expense(amount, category)
        self.transactions.append(expense)

    def show_transactions(self):
        """Display all transactions."""
        if not self.transactions:
            print("No transactions found.")
            return

        print("\nTransaction History")
        print("-------------------")

        for transaction in self.transactions:
            transaction.display()

    def get_balance(self):
        """Calculate and return the current balance."""
        balance = 0

        for transaction in self.transactions:
            if isinstance(transaction, Income):
                balance += transaction.amount
            else:
                balance -= transaction.amount

        return balance