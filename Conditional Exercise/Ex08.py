# Exercise 8: Character type
# Take one character and print whether it is a Vowel, Consonant, Digit orSpecial character.
# Hint: .isdigit(), .isalpha(), and .lower() in "aeiou".

char = input("Enter a character: ")

if char.isdigit():
    print("It is a Digit.")
elif char.isalpha():
    if char.lower() in "aeiou":
        print("It is a Vowel.")
    else:
        print("It is a Consonant.")
else:
    print("It is a Special character.")
