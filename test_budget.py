"""
Project: Personal Budget Tracker
Author: Komalpreet Kaur
Purpose: Unit tests for the BudgetManager class.
Date: July 07, 2026
"""

import unittest
from budget import BudgetManager


class TestBudgetManager(unittest.TestCase):
    """Test cases for the BudgetManager class."""

    def setUp(self):
        """Create a new BudgetManager before each test."""
        self.budget = BudgetManager()

    def test_add_income(self):
        """Test adding income."""
        self.budget.add_income(1000)
        self.assertEqual(self.budget.get_balance(), 1000)

    def test_add_expense(self):
        """Test adding an expense."""
        self.budget.add_income(1000)
        self.budget.add_expense(250, "Food")
        self.assertEqual(self.budget.get_balance(), 750)

    def test_multiple_transactions(self):
        """Test multiple income and expense transactions."""
        self.budget.add_income(2000)
        self.budget.add_income(500)
        self.budget.add_expense(300, "Rent")
        self.budget.add_expense(200, "Gas")

        self.assertEqual(self.budget.get_balance(), 2000)

    def test_empty_budget(self):
        """Test the balance of a new budget."""
        self.assertEqual(self.budget.get_balance(), 0)

    def test_transaction_count(self):
        """Test the number of transactions."""
        self.budget.add_income(100)
        self.budget.add_expense(50, "Food")

        self.assertEqual(len(self.budget.transactions), 2)


if __name__ == "__main__":
    unittest.main()