# Expense Tracker

## Objective

Create a console-based application that records and reviews daily expenses. This project focuses on CSV file handling, exception handling, validation, and basic expense reporting.

## Features

- Add an expense with date, category, description, and amount.
- Save every new record safely to a CSV file.
- Load previously saved records on startup.
- View all expenses in a formatted table.
- Filter expenses by category.
- Calculate the total amount spent.
- Generate a report with total entries, total spending, highest expense, and category-wise totals.
- Sort expenses by amount.
- Handle missing files, invalid dates, empty fields, and invalid amounts gracefully.

## Technologies Used

- Python 3
- CSV file handling
- Exception handling
- Functions, lists, and dictionaries

## Folder Structure

```text
expense_tracker/
|-- main.py          # Menu, validation, and report logic
|-- file_handler.py  # CSV loading and saving functions
|-- expenses.csv     # Persistent expense records
`-- README.md
```

## How to Run

1. Open a terminal in this folder.
2. Run:

```powershell
python main.py
```

No external packages are required.

## Sample Input and Output

```text
Enter your choice: 1
Date (YYYY-MM-DD): 2026-12-11
Category: Travel
Description: Bus ticket
Amount: 120.50
Expense added and saved successfully.

===== Expense Summary =====
Total Entries: 1
Total Spent: 120.50
Highest Expense: Travel - 120.50
Category-wise Totals:
  Travel: 120.50
```

## Author

Shivraj Kadam
