"""
Exercise 4. String Slicing and Substring Removal
Practice Problem: Write a function to remove characters from a string starting
from index 0 up to n and return a new string.
"""
# str = "pynative"
# n = int(input("Enter a number : "))
# new_str = str[0:n]
# print(str[n:])

def remove_chr(word , n):
    new = word[n: ]
    return new
print(remove_chr("pynative",4))