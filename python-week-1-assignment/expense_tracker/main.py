"""Menu-driven Expense Tracker."""

from datetime import datetime
from file_handler import load_expenses, save_expense


def text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def date_input():
    while True:
        value = input("Date (YYYY-MM-DD): ").strip()
        try:
            return datetime.strptime(value, "%Y-%m-%d").strftime("%Y-%m-%d")
        except ValueError:
            print("Invalid date. Use YYYY-MM-DD.")


def amount_input():
    while True:
        try:
            amount = float(input("Amount: ").strip())
            if amount > 0:
                return amount
        except ValueError:
            pass
        print("Invalid amount. Enter a positive numeric value.")


def show_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print("\n" + "=" * 94)
    print(f"{'Date':<14}{'Category':<20}{'Description':<44}{'Amount':>14}")
    print("-" * 94)
    for item in expenses:
        print(f"{item['Date']:<14}{item['Category']:<20}{item['Description']:<44}{item['Amount']:>13.2f}")
    print("=" * 94)


def report(expenses):
    if not expenses:
        print("No expenses found.")
        return
    total = sum(item["Amount"] for item in expenses)
    highest = max(expenses, key=lambda item: item["Amount"])
    categories = {}
    for item in expenses:
        categories[item["Category"]] = categories.get(item["Category"], 0) + item["Amount"]
    print("\n===== Expense Summary =====")
    print(f"Total Entries: {len(expenses)}\nTotal Spent: {total:.2f}")
    print(f"Highest Expense: {highest['Category']} - {highest['Amount']:.2f}")
    print("Category-wise Totals:")
    for category, value in sorted(categories.items()):
        print(f"  {category}: {value:.2f}")


def main():
    expenses = load_expenses()
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense\n2. View All Expenses\n3. Filter by Category")
        print("4. View Total Expenses\n5. Generate Summary Report\n6. Sort by Amount\n7. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            item = {"Date": date_input(), "Category": text("Category: "),
                    "Description": text("Description: "), "Amount": amount_input()}
            if save_expense(item):
                expenses.append(item)
                print("Expense added and saved successfully.")
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            category = text("Enter category: ").lower()
            show_expenses([item for item in expenses if item["Category"].lower() == category])
        elif choice == "4":
            print(f"Total expenses: {sum(item['Amount'] for item in expenses):.2f}")
        elif choice == "5":
            report(expenses)
        elif choice == "6":
            show_expenses(sorted(expenses, key=lambda item: item["Amount"], reverse=True))
        elif choice == "7":
            print("Thank you for using the Expense Tracker.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
