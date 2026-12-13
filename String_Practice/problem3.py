# Exercise 3. Append new string in the middle of a given string
# Practice Problem: Given two strings, s1 and s2, create a new string by appending
# s2 in the middle of s1.
s1 = "Ault" 
s2 = "Kelly"
# Expected Output: AuKellylt
mid = len(s1)//2
print(mid)
new = s1[0:mid] + s2 + s1[mid:]
print(new)