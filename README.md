# Personal Budget Tracker

**Video Presentation:**
(Add your unlisted YouTube video link here)

## About This Project

Hello, my name is Komalpreet Kaur. This project is a Personal Budget Tracker made using Python.

The purpose of this program is to help users keep track of their money. Users can add income, record expenses, check their balance, and save their information so they can use it later.

This project was created for my Python Programming course and shows my understanding of the topics from Chapters 8–11.

---

## What The Program Can Do

* Add income
* Add expenses
* Show all transactions
* Calculate the current balance
* Save budget information
* Load saved budget information
* Handle incorrect user input
* Test important parts of the program

---

## Files In This Project

```
Project_8_11_KomalpreetKaur/

├── main.py
├── budget.py
├── transaction.py
├── file_manager.py
├── data.json
│
├── tests/
│   └── test_budget.py
│
└── README.md
```

---

## Python Topics Used

### Functions

I used functions to organize my code and avoid repeating the same work.

Examples:

* Adding income
* Adding expenses
* Saving data
* Loading data

### Classes and Object-Oriented Programming

I created classes to organize different parts of the program:

* `Transaction` - stores basic transaction information
* `Income` - stores money coming into the account
* `Expense` - stores money spent
* `BudgetManager` - manages all transactions

### Inheritance

The `Income` and `Expense` classes use inheritance from the `Transaction` class. This helps reuse code and keep the program organized.

### File Handling and JSON

The program saves transactions in a JSON file. This allows the user to close the program and load their information later.

### Exception Handling

I used `try` and `except` blocks to prevent the program from crashing when the user enters incorrect information.

### Testing

I created unit tests using Python's `unittest` library to check that the main features of the program work correctly.

---

## How To Run The Program

1. Download or clone this repository.
2. Open the project folder.
3. Run:

```
python main.py
```

4. Follow the menu options shown on the screen.

---

## How To Run Tests

To run the tests, use:

```
python -m unittest discover tests
```

The tests check if adding income, adding expenses, and calculating the balance work correctly.

---

## Example Menu

```
===== Personal Budget Tracker =====

1. Add Income
2. Add Expense
3. View Transactions
4. View Balance
5. Save Data
6. Load Data
7. Exit
```

---

## Future Improvements

In the future, I would like to add:

* A better user interface
* Monthly spending reports
* Charts for expenses
* More options for managing transactions

---

## Final Thoughts

Building this project helped me understand how Python programs can be organized into multiple files. I learned how classes, functions, file storage, and testing work together to create a complete application.
