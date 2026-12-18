# Exercise 14. N-th Character Removal
# Practice Problem: Write a program to remove the character at index i from a string.
# Exercise Purpose: Since Python strings are Immutable (you can’t just delete a character at an index), 
# this exercise teaches you how to “reconstruct” a string by skipping over a specific part.

i = int(input("enter the index: "))
str1 = "Python"
before = str1[:i]
after = str1[i+1:]
final = before + after
print(final)