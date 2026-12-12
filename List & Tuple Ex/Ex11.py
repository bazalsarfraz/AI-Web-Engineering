# Exercise 11: Second highest

# Find the second highest score with a loop only. Don't use sort() or max().


scores = [45, 82, 67, 91, 73]

highest = second_highest = float('-inf')

for score in scores:
    if score > highest:
        second_highest = highest
        highest = score
    elif score > second_highest and score != highest:
        second_highest = score

print(f"The second highest score is {second_highest}.")