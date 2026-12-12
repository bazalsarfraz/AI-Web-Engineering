# Exercise 5: Even and odd
# Using list comprehension, make two lists from the numbers 1 to 15: one with the even numbers and one with the odd numbers

even_numbers = [x for x in range(1, 16) if x % 2 == 0]
odd_numbers = [x for x in range(1, 16) if x % 2 != 0]

print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)