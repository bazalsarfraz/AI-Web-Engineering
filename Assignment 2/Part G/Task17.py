# Task 17: count() and find()

text = "banana bread"

#  Count how many times "a" appears, find the index where  "bread" starts, and find "cake" . Write a comment explaining the -1 .

count_a = text.count("a")  # Count how many times "a" appears in the text
index_bread = text.find("bread")  # Find the index where "bread" starts
index_cake = text.find("cake")  # Find the index of "cake" in the text

print(count_a)  # Print the count of "a"
print(index_bread)  # Print the index where "bread" starts
print(index_cake)  # Print the index of "cake"

# Reason: The find() method returns -1 when the specified substring is not found in the string. In this case, "cake" is not present in "banana bread", so it returns -1.