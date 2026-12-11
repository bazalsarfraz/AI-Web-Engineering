#Part C: Slicing

# Remember: string[start:end] includes start and stops before end .
# Task 7: Slice a city name
# First write the index of every letter as a comment, then print:

city = "Faisalabad"

# 1. Faisal using [start:end]

slice1 = city[0:6]
print(slice1)

# 2. Fai by leaving out the start
slice2 = city[0:3]
print(slice2)

# 3. abad by leaving out the end
slice3 = city[4:8]
print(slice3)

# 4. aba using two negative indexes
slice4 = city[-5:-2]
print(slice4)

# 5. the last letter using -1
slice5 = city[-1]
print(slice5)