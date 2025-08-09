import os
from datetime import datetime
import matplotlib.pyplot as plt

FILE_NAME = "expenses.txt"

def load_expenses():
    expenses = []
    if os.path.isfile(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    parts = line.split("|")
                    if len(parts) >= 3:
                        amount = float(parts[0].strip())
                        category = parts[1].strip()
                        date_str = parts[2].strip()
                        description = parts[3].strip() if len(parts) == 4 else ""
                        expenses.append({
                            "amount": amount,
                            "category": category,
                            "date": date_str,
                            "description": description
                        })
    return expenses

def save_expenses(expenses):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        for e in expenses:
            f.write(f"{e['amount']} | {e['category']} | {e['date']} | {e['description']}\n")

def add_expense(expenses):
    try:
        amount = float(input("Enter amount spent: "))
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return
    category = input("Enter category (e.g., Food, Transport): ").strip()
    date_input = input("Enter date (YYYY-MM-DD) or leave blank for today: ").strip()
    if date_input == "":
        date_str = datetime.today().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(date_input, "%Y-%m-%d")
            date_str = date_input
        except ValueError:
            print("Invalid date format! Please use YYYY-MM-DD.")
            return
    description = input("Optional description: ").strip()

    expenses.append({
        "amount": amount,
        "category": category,
        "date": date_str,
        "description": description
    })
    save_expenses(expenses)
    print("Expense added successfully!")

def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\nAll expenses:")
    print(f"{'Amount':>10} | {'Category':<15} | {'Date':<10} | Description")
    print("-" * 60)
    for e in expenses:
        print(f"{e['amount']:10.2f} | {e['category']:<15} | {e['date']:<10} | {e['description']}")

def plot_expenses_by_category(expenses):
    if not expenses:
        print("No expenses to plot.")
        return

    category_totals = {}
    for e in expenses:
        category_totals[e["category"]] = category_totals.get(e["category"], 0) + e["amount"]

    categories = list(category_totals.keys())
    totals = list(category_totals.values())

    plt.figure(figsize=(8,5))
    plt.bar(categories, totals, color='skyblue')
    plt.xlabel("Category")
    plt.ylabel("Total Amount Spent")
    plt.title("Expenses by Category")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def main():
    expenses = load_expenses()
    print("Welcome to Expense Tracker!")

    while True:
        print("\nChoose an option:")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Show Expenses by Category (Graph)")
        print("4. Exit")

        choice = input("Enter choice (1-4): ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            plot_expenses_by_category(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please enter 1-4.")

if __name__ == "__main__":
    main()
