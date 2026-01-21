import os

def add_expense():
    item = input("Expense name (e.g. Food, Rent): ")
    amount = input("Amount: ")
    with open("expenses.txt", "a") as f:
        f.write(f"{item},{amount}\n")
    print("saved ")

def show_summary():
    if not os.path.exists("expenses.txt"):
        print("No expenses recorded yet.")
        return

    expense_dict = {}
    total = 0

    with open("expenses.txt", "r") as f:
        for line in f:
            item, amount = line.strip().split(",")
            amount = int(amount)
            expense_dict[item] = expense_dict.get(item, 0) + amount
            total += amount

    print("\n--- Expense Report ---")
    for item, amt in expense_dict.items():
        print(f"{item}: ₹{amt}")
    print("----------------------")
    print(f"Total Expense: ₹{total}\n")

while True:
    print("1. Add new expense\n2. View report\n3. Exit")
    choice = input("Choose an option: ")

    if choice == '1':
        add_expense()
    elif choice == '2':
        show_summary()
    elif choice == '3':
        print("Goodbye")
        break
    else:
        print("Invalid choice.")
