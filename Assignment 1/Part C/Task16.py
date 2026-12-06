#Task 16. Challenge: shop bill. The price and quantity arrive as text: price = "1250.50", qty ="3". Convert them, work out the subtotal, add a 10% service charge, then print the total rounded to 2 decimals and as a whole number

price = "1250.50"
qty = "3"

price = float(price)
qty = int(qty)

total = price * qty

print("total: " + str(total))

#add 10% service charges

Subtotal = total * 1.10
print("Subtotal with tax: " + str(Subtotal))

rounded_total = round(Subtotal, 2)
print("Rounded total: " + str(rounded_total))

whole_number = int(rounded_total)
print("Whole number: " + str(whole_number))




#solve error

#Run int("3.5") and write the error message in a comment. Then fix it so it prints 3. Hint: convert to float first.

#print(int("3.5"))


#error came :   print(int("3.5"))
         # ~~~^^^^^^^
#ValueError: invalid literal for int() with base 10: '3.5'

#solution is to convert to float first and then to int

print(int(float("3.5")))