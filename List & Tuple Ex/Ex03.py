# Exercise 3: Shopping list
# Start with ["bread", "milk", "eggs"]. Then:
# ● append "rice"
# ● insert "sugar" at index 1
# ● remove "milk"
# ● pop() the last item and print what was popped

print("Shopping List")



shopping_list = ["bread", "milk", "eggs"]
print("Original list:", shopping_list)

shopping_list.append("rice")
print("After appending 'rice':", shopping_list)

shopping_list.insert(1, "sugar")
print("After inserting 'sugar' at index 1:", shopping_list)

shopping_list.remove("milk")
print("After removing 'milk':", shopping_list)

popped_item = shopping_list.pop()
print("After popping the last item:", shopping_list)
print("Popped item:", popped_item)