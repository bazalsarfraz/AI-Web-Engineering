# Exercise 4: Divisible by 5 and 11
# Check whether a number is divisible by both 5 and 11. Use % and and.

number = float(input("Enter any number: "))

if number % 5 == 0 and number % 11 == 0:
    print(f"{number} is divisible by both 5 and 11.")
else:
    print(f"{number} is not divisible by both 5 and 11.")