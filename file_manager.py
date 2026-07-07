"""
Project: Personal Budget Tracker
Author: Komalpreet Kaur
Purpose: This file is used to save and load budget data using JSON.
Date: July 07, 2026
"""

import json
from transaction import Income, Expense


def save_data(budget_manager, filename):
    """
    Save all transactions to a JSON file.
    """

    data = []

    for transaction in budget_manager.transactions:
        if isinstance(transaction, Income):
            transaction_type = "Income"
        else:
            transaction_type = "Expense"

        data.append({
            "type": transaction_type,
            "amount": transaction.amount,
            "category": transaction.category
        })

    try:
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

        print("Data saved successfully!")

    except Exception as error:
        print("Error saving data:", error)


def load_data(budget_manager, filename):
    """
    Load transactions from a JSON file.
    """

    try:
        with open(filename, "r") as file:
            data = json.load(file)

        budget_manager.transactions.clear()

        for item in data:
            if item["type"] == "Income":
                budget_manager.add_income(item["amount"])
            else:
                budget_manager.add_expense(
                    item["amount"],
                    item["category"]
                )

        print("Data loaded successfully!")

    except FileNotFoundError:
        print("No saved file found.")

    except json.JSONDecodeError:
        print("The file contains invalid data.")

    except Exception as error:
        print("Something went wrong:", error)