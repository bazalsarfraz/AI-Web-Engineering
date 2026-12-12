# Exercise 10: Mobile package
# Take the balance and the package price. If the balance is enough, print “Package
# activated” and the remaining balance. Otherwise, print how much more is needed.


balance = float(input("Enter your balance: "))
package_price = float(input("Enter the package price: "))

if balance >= package_price:
    print("Package activated.")
    print(f"Remaining balance: {balance - package_price}")
else:
    print(f"Insufficient balance. You need {package_price - balance} more.")