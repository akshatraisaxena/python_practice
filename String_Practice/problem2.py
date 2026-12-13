# Exercise 2. Create a string made of the middle three characters
# Practice Problem: Write a program to create a new string made of the middle three characters 
# of an input string of odd length.
str1 = "JhonDipPeta"
mid = len(str1)//2
print(mid)
new = str1[mid-1:mid+2]
print(new)