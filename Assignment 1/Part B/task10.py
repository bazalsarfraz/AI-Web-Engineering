#Task 10. Number functions. For x = -7.65 print abs(x), round(x, 1) and round(x). Then print pow(2, 10) and divmod(125, 60).

x = -7.65
print(abs(x))          # Output: 7.65 #Explaination: The abs() function returns the absolute value of a number, which is the non-negative value of that number. In this case, abs(-7.65) returns 7.65.

print(round(x, 1))    # Output: -7.6  #Explaination: The round() function rounds a number to a specified number of decimal places. In this case, round(-7.65, 1) rounds -7.65 to one decimal place, resulting in -7.6.

print(round(x))       # Output: -8  #Explaination: The round() function rounds a number to the nearest integer. In this case, round(-7.65) rounds -7.65 to the nearest integer, which is -8.

print(pow(2, 10))     # Output: 1024 #Explaination: The pow() function returns the value of a number raised to a power. In this case, pow(2, 10) returns 2 raised to the power of 10, which is 1024.

print(divmod(125, 60)) # Output: (2, 5) #Explaination: The divmod() function takes two numbers and returns a tuple containing the quotient and the remainder when the first number is divided by the second number. In this case, divmod(125, 60) returns (2, 5), where 2 is the quotient (125 divided by 60) and 5 is the remainder.
