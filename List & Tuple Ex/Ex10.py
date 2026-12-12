# Exercise 10: List of tuples

# 1. Loop through the list and print each student as Ali scored 85.

 
# 3. Make a list of the names of students who passed (marks 70 or above).




students = [("Ali", 85), ("Sara", 92), ("Ahmed", 76), ("Hina", 64)]


# 1. Loop through the list and print each student as Ali scored 85.
for student in students:
    name, marks = student
    print(f"{name} scored {marks}.")
# 2. Find the topper.
topper = max(students, key=lambda x: x[1])
print(f"The topper is {topper[0]} with marks {topper[1]}.")
# 3. Make a list of the names of students who passed (marks 70 or above).
passed_students = [name for name, marks in students if marks >= 70] 
print(f"Students who passed: {', '.join(passed_students)}.")
        