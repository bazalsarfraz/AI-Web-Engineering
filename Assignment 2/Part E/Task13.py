# Task 13: Fix the error age = 20 . Run print("Ayesha is " + age) and copy the error into a comment. Then fix it with an f-string.


age = 20
# print("Ayesha is " + age)

#error: TypeError: can only concatenate str (not "int") to str  This will cause a TypeError because you cannot concatenate a string and an integer.
fixed_age = f"Ayesha is {age} years old"  # Using an f-string to fix the error
print(fixed_age)  # Print the fixed string