# Exercise 11. Prefix/Suffix Check
# Practice Problem: Check if a given URL starts with “https” and ends with “.com”.

# Exercise Purpose: This exercise teaches Boolean Validation. Methods like .startswith() and .endswith() 
# are cleaner and less error-prone than manual slicing for verifying file formats, protocols, 
# or naming conventions.

str1 = "https://google.com"
if str1.startswith("https") and str1.endswith(".com"):
    flag = True
else:
    flag = False
print(flag)