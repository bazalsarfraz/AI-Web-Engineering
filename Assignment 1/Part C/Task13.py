#Task 13. Numeric conversion. For x = 1 and y = 2.8 print float(x), int(y) and complex(x). In a comment, explain why int(2.8) is not 3.

x = 1
y = 2.8

print(float(x))

print(int(y))

print(complex(x))

# int(2.8) is not 3 because the int() function truncates the decimal part and returns only the integer part of the number, which is 2 in this case.