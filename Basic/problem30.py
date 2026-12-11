# Exercise 35. Digit Detection in Strings
# Practice Problem: Write a program to check if a user-entered string contains 
# any numeric digits. Use a for loop to examine each character.
string = input("Enter your sentence : ")
contains_digit = False
for char in string:
    if char.isdigit():
        contains_digit = True
        break
if contains_digit:
    print("Digit found")
else:
    print("No digit found")