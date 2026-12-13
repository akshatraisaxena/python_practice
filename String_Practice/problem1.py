# Exercise 1. Create a string made of the first, middle, and last character
# Practice Problem: Write a program to create a new string made of an input 
# string’s first, middle, and last characters.
str1 = "James"
f_char = str1[0]
l_char = str1[-1]

res = len(str1)
middle_index = int(res / 2)
m_char = str1[middle_index]

final_str = f_char + m_char + l_char
print(final_str)