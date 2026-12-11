"""CSV file handling for Expense Tracker records."""

import csv
from pathlib import Path


DATA_FILE = Path(__file__).with_name("expenses.csv")
HEADERS = ["Date", "Category", "Description", "Amount"]


def load_expenses():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
            return [{**row, "Amount": float(row["Amount"])} for row in csv.DictReader(file)]
    except (OSError, csv.Error, ValueError, KeyError) as error:
        print(f"Could not load saved expenses: {error}")
        return []


def save_expense(expense):
    try:
        has_content = DATA_FILE.exists() and DATA_FILE.stat().st_size > 0
        with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=HEADERS)
            if not has_content:
                writer.writeheader()
            writer.writerow(expense)
        return True
    except OSError as error:
        print(f"Could not save expense: {error}")
        return False
