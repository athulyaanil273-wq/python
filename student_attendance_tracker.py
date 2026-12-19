
attendance = {}

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("\nEnter student name: ")
    days = int(input("Enter total days present: "))
    total_days = int(input("Enter total working days: "))

    if total_days <= 0 or days < 0 or days > total_days:
        print("Invalid attendance details!")
        continue

    percentage = (days / total_days) * 100
    attendance[name] = percentage

print("\n--- Attendance Report ---")

for name, percentage in attendance.items():
    status = "Eligible" if percentage >= 75 else "Shortage"

    print(f"{name}: {percentage:.2f}% - {status}")
