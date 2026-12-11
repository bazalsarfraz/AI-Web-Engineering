# Task 8: Slice a phone number
# Python Strings Assignment
# Page 3 of 8
# phone = "0300-1234567" . Print the network code (the first 4 characters), the number
# after the dash, and the last 3 digits using a negative index.


phone = "0300-1234567"
print(phone[0:4])  # Network code
print(phone[5:12])  # Number after the dash
print(phone[-3:])   # Last 3 digits