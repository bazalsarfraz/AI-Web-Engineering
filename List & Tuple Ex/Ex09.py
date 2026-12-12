# Exercise 9: Vote counter

# Use count() to count the votes for A, B and C, and index() to find the position of the first "C"

votes = ("A", "B", "A", "C", "A", "B")

print(f"Votes for A: {votes.count('A')}")
print(f"Votes for B: {votes.count('B')}")
print(f"Votes for C: {votes.count('C')}")
print(f"Position of first 'C': {votes.index('C')}")
