# Level 3: Tuples
# Exercise 8: Student record

# 1. Unpack it into roll_no, name, marks and print each one with an f-string.
# 2. Try student[2] = 95 and write down the error you get.
# 3. Now update the marks the correct way: convert the tuple to a list, change the marks,
# then convert it back to a tuple.

student = ("BSIT-12", "Sara", 88)

roll_no, name, marks = student

print(f"Roll No: {roll_no}")
print(f"Name: {name}")
print(f"Marks: {marks}")

# 2. Try student[2] = 95 and write down the error you get.
# student[2] = 95  # This will raise a TypeError: 'tuple' object does not support item assignment

# 3. Now update the marks the correct way: convert the tuple to a list, change the marks,
# then convert it back to a tuple.
student_list = list(student)
student_list[2] = 95
student = tuple(student_list)

print(f"Updated Marks: {student[2]}")