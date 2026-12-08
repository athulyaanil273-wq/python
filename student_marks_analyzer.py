
marks = []

n = int(input("Enter number of students: "))

for i in range(n):
    score = float(input(f"Enter marks of student {i + 1}: "))
    marks.append(score)

average = sum(marks) / n
highest = max(marks)
lowest = min(marks)

passed = 0
for score in marks:
    if score >= 40:
        passed += 1

print("\n--- Student Performance Report ---")
print("Average Marks:", round(average, 2))
print("Highest Marks:", highest)
print("Lowest Marks:", lowest)
print("Students Passed:", passed)
print("Students Failed:", n - passed)
