import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"

# Load data from file
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return {"budget": {}, "expenses": []}

# Save data to file
def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

# Add a new expense
def add_expense(data):
    date = input("Enter date (YYYY-MM-DD): ")
    amount = float(input("Enter amount: "))
    category = input("Enter category (e.g., Food, Transport, Utilities): ")
    description = input("Enter description: ")

    data["expenses"].append({
        "date": date,
        "amount": amount,
        "category": category,
        "description": description
    })
    print("Expense added successfully.")

# View all expenses or filter by month/category
def view_expenses(data):
    choice = input("View (a)ll, by (m)onth, or by (c)ategory? ").lower()
    expenses = data["expenses"]

    if choice == 'm':
        month = input("Enter month (YYYY-MM): ")
        expenses = [e for e in expenses if e["date"].startswith(month)]
    elif choice == 'c':
        category = input("Enter category: ")
        expenses = [e for e in expenses if e["category"].lower() == category.lower()]

    if not expenses:
        print("No matching expenses found.")
        return

    for e in expenses:
        print(f"{e['date']} - ${e['amount']:.2f} - {e['category']} - {e['description']}")

# Set monthly budget
def set_budget(data):
    month = input("Enter month (YYYY-MM): ")
    amount = float(input("Enter monthly budget amount: "))
    data["budget"][month] = amount
    print("Budget set successfully.")

# View budget vs actual expenses
def view_budget_status(data):
    month = input("Enter month to view (YYYY-MM): ")
    budget = data["budget"].get(month, None)
    expenses = [e for e in data["expenses"] if e["date"].startswith(month)]
    total_spent = sum(e["amount"] for e in expenses)

    print(f"\nMonth: {month}")
    print(f"Total Spent: ${total_spent:.2f}")
    if budget is not None:
        print(f"Budget: ${budget:.2f}")
        print(f"Remaining: ${budget - total_spent:.2f}")
    else:
        print("No budget set for this month.")

# Main menu
def main():
    data = load_data()

    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Set Monthly Budget")
        print("4. View Budget Status")
        print("5. Save & Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(data)
        elif choice == "2":
            view_expenses(data)
        elif choice == "3":
            set_budget(data)
        elif choice == "4":
            view_budget_status(data)
        elif choice == "5":
            save_data(data)
            print("Data saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()