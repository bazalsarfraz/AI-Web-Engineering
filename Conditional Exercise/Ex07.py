# Exercise 7: Shop discount
# Take the bill amount and print the discount and the final amount.

# 5000 or more 10%
# 2000 to 4999 5%
# Below 2000 None
bill_amount = float(input("Enter the bill amount: "))

if bill_amount >= 5000:
    discount = bill_amount * 0.10
    final_amount = bill_amount - discount
    print(f"Discount: {discount}")
    print(f"Final amount: {final_amount}")
elif bill_amount >= 2000:
    discount = bill_amount * 0.05
    final_amount = bill_amount - discount
    print(f"Discount: {discount}")
    print(f"Final amount: {final_amount}")
else:
    print("No discount available.")

