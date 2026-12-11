# Task 10: replace()
# Print the line with Lahore replaced by Karachi . Then
# print line again, and write a comment explaining why it did not change.

line = "I live in Lahore"

print(line.replace("Lahore", "Karachi")) # Replace "Lahore" with "Karachi" and print the result

print(line) # Print the original line again
# Reason: The replace() method returns a new string with the specified replacements, but it does not modify the original string. Therefore, the original line remains unchanged after the replace() method is called.