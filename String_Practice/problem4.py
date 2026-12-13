# Exercise 4. Create a new string made of the first, middle, and last characters of each input string
# Practice Problem: Given two strings, s1 and s2, create a new string from the first, 
# middle, and last characters of each input string.

s1 = "America" 
s2 = "Japan"

s1_f = s1[0]
s2_f = s2[0]

s1_l = s1[-1]
s2_l = s2[-1]

res = len(s1)
middle_index = int(res / 2)
s1_m = s1[middle_index]
 
res = len(s2)
middle_index = int(res / 2)
s2_m = s2[middle_index]

final = s1_f + s2_f + s1_m + s2_m + s1_l + s2_l
print(final)