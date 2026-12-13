# Exercise 8. Find all occurrences of a substring in a given string by ignoring the case
# Practice Problem: Write a program to find the total count of the substring “USA” in a given string, 
# ignoring the case (i.e., both “usa” and “USA” should be counted).
str1 = "Welcome to USA. usa awesome, isn't it?"
new = str1.lower()
frequency = new.count("usa")
print(frequency)

# More optimized
# str1 = "Welcome to USA. usa awesome, isn't it?"
# sub_string = "USA"

# convert both to lower case
# temp_str = str1.lower()
# count = temp_str.count(sub_string.lower())

# print("The USA count is:", count)