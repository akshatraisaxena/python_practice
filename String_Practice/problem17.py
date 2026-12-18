# Exercise 17. Lowercase First
# Practice Problem: Write a program to arrange string characters such that all lowercase letters come first, 
# followed by all uppercase letters.

# Exercise Purpose: This exercise introduces Conditional Filtering and Reassembly. It’s a common pattern in 
# data sorting: you need to group items by a specific property (in this case, “casing”) while preserving their relative order.

str1 = "PyNaTive"
splited = list(str1)
lower = [ ]
upper = [ ]
for char in splited:
    if char.islower():
        lower.append(char)
    if char.isupper():
        upper.append(char)

final = "".join(lower+upper)

print(splited)
print(lower)
print(upper)
print(final)