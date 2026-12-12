# Pet Food Recommendation
# Problem: Recommend a type of pet food based on the pet's species and age. (e.g., Dog: <2 years - Puppy food, Cat: >5 years - Senior cat food).


print("Welcome to the Pet Food Recommendation System!")
species = input("Enter your pet's species (Dog/Cat): ").strip().lower()
age = int(input("Enter your pet's age: "))

if species == "dog":
    if age < 2:
        print("Recommend: Puppy food")
    else:
        print("Recommend: Adult dog food")
elif species == "cat":
    if age > 5:
        print("Recommend: Senior cat food")
    else:
        print("Recommend: Adult cat food")
else:
    print("Sorry, we don't have recommendations for that species.")