# Exercise 9: Triangle checker
# Take three sides. If any two sides add up to no more than the third, print “Not a valid
# triangle”. Otherwise print its type: Equilateral (all equal), Isosceles (two equal) or Scalene
# (none equal).

side1 = float(input("Enter the first side: "))
side2 = float(input("Enter the second side: "))
side3 = float(input("Enter the third side: "))

if side1 + side2 <= side3 or side1 + side3 <= side2 or side2 + side3 <= side1:
    print("Not a valid triangle.")
elif side1 == side2 == side3:
    print("Equilateral triangle.")
elif side1 == side2 or side1 == side3 or side2 == side3:
    print("Isosceles triangle.")
else:
    print("Scalene triangle.")