"""
Exercise 3. String Indexing and Even Slicing
Practice Problem: Display only those characters which are present at an even index
number in given string.
"""
str = "pynative"
new_str = str[0::2]
for char in new_str:
    print(char)
print(new_str)