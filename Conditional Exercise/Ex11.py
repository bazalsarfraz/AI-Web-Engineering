# Exercise 11: University admission
# A student is eligible if (Matric 60% or above and Inter 50% or above), or Entry test 70 or above. Take all three and print Eligible or Not eligible.

print("University Admission")
matric_percentage = float(input("Enter Matric percentage: "))
inter_percentage = float(input("Enter Inter percentage: "))
entry_test_score = float(input("Enter Entry test score: "))

if (matric_percentage >= 60 and inter_percentage >= 50) or entry_test_score >= 70:
    print("Eligible")
else:
    print("Not eligible")