# Exercise 6: Rotate a list
# Use slicing only to move the first two items to the end

r = [1, 2, 3, 4, 5]
r = r[2:] + r[:2]
print(r)