# Simple Expense Tracker

expenses = []

def add_expense():
    description = input("Enter expense description: ")
    amount = float(input("Enter amount ($): "))

    expenses.append({
        "description": description,
        "amount": amount
    })

    print("Expense added successfully!")

def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    total = 0

    print("\n--- Expense List ---")

    for expense in expenses:
        print(expense["description"], "- $", expense["amount"])
        total += expense["amount"]

    print("Total Expenses: $", total)

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
