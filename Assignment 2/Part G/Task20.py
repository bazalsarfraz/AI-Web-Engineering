# Bonus challenge: Clean an email address

email = " Hamza.Ali@Gmail.com "

# A student typed this email with extra spaces and capital letters. Do each step and print the result:

# 1. Remove the spaces and make it all small. Store it in clean .

remove_spaces = email.strip()
clean = remove_spaces.lower()
print(clean)

# 2. Check that "@" is in clean.
if "@" in clean:
    print("The email contains '@'")
else:
    print("The email does not contain '@'")

# 3. Check that clean ends with ".com" .
if clean.endswith(".com"):
    print("The email ends with '.com'")
else:
    print("The email does not end with '.com'")

# 4. Find the index of "@" and store it in at .
at = clean.index("@")
print(f"The index of '@' is {at}")

# 5. Slice clean from the start up to at to get the username.
username = clean[:at]
print(f"The username is {username}")

# 6. Print the username with an f-string.
print(f"The cleaned username is: {username}")