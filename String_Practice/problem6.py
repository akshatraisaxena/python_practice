# Exercise 6. Find the last position of a given substring
# Practice Problem: Write a program to find the last index of the substring “Emma” in a given string.

# Exercise Purpose: While the .find() method searches from the beginning of a string, the .rfind() method (Reverse Find)
# locates the most recent occurrence of a specified pattern. This functionality is essential when parsing file paths or
# URLs that require identification of the final delimiter.

str1 = "Emma is a data scientist who knows Python. Emma works at google."
last = str1.rfind("Emma")
print(last)