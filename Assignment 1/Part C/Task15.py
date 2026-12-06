#Task 15. Text or number? Print "45" + "55" and int("45") + int("55"). Then create age = 21 and print "Ali is " + str(age) + " years old". In a comment, explain what happens without str().

print("44" + "55")
print(int("44") + int("55"))
age = 21

print("Ali is " + str(age) + " years old.")

# Without str(), Python will raise a TypeError because it cannot concatenate a string and an integer. The str() function converts the integer to a string, allowing for proper concatenation.