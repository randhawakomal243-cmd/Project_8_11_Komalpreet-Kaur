"""
Project: Personal Budget Tracker
Author: Komalpreet Kaur
Purpose: This file contains the Transaction class and its child classes.
Date: July 07, 2026
"""

class Transaction:
    """Represents a single money transaction."""

    def __init__(self, amount, category):
        self.amount = amount
        self.category = category

    def display(self):
        print(f"${self.amount:.2f} - {self.category}")


class Income(Transaction):
    """Represents income."""

    def __init__(self, amount, category="Income"):
        super().__init__(amount, category)


class Expense(Transaction):
    """Represents an expense."""

    def __init__(self, amount, category):
        super().__init__(amount, category)