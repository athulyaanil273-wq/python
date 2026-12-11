
expenses = {}

n = int(input("How many expenses do you want to add? "))

for i in range(n):
    category = input("Enter category: ").title()
    amount = float(input("Enter amount: "))

    expenses[category] = expenses.get(category, 0) + amount

print("\n--- Expense Report ---")

total = 0

for category, amount in expenses.items():
    print(f"{category}: Rs. {amount:.2f}")
    total += amount

print("----------------------")
print(f"Total Expenses: Rs. {total:.2f}")

highest = max(expenses, key=expenses.get)
print("Highest Spending Category:", highest)
