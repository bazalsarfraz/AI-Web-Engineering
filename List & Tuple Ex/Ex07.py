# Exercise 7: Copy or not?
# Make a = [1, 2, 3], then b = a and c = a.copy(). Append 4 to a, then print a, b and c. In a comment, explain why b changed but c did not.

a = [1, 2, 3]
b = a
c = a.copy()

a.append(4)

print("a:", a)
print("b:", b)
print("c:", c)

# b changed because it is a reference to the same list as a, so when a is modified, b reflects the same change.
# c did not change because it is a copy of the original list, so modifications to the original list do not affect the copy.