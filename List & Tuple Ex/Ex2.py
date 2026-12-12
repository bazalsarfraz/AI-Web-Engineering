# Exercise 2: Marks report

marks = [78, 92, 65, 88, 54]

# Print the total, the average, the highest, the lowest, and how many marks are above 70 (use a loop)

highest = max(marks)
lowest = min(marks)

total = sum(marks)
average = total / len(marks)

count_above_70 = 0
for mark in marks:
    if mark > 70:
        count_above_70 += 1

print(f"Total: {total}")
print(f"Average: {average}")
print(f"Highest: {highest}")
print(f"Lowest: {lowest}")
print(f"Number of marks above 70: {count_above_70}")