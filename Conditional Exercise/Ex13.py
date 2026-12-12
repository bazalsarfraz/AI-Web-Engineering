print("Password Strength Checker")

password = str(input("Enter your password: "))

if len(password) > 10:
    print("Password is strong.")
elif len(password) > 6 and len(password) < 10:
    print("Password is Medium.")
else:
    print("Password is weak.")    
