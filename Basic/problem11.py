"""
Exercise 11. Removing Duplicates from a List
Practice Problem: Write a script that takes a list containing duplicate items and 
returns a new list with only unique elements.
"""
data = [1, 2, 2, 3, 4, 4, 4, 5]
unique = [ ]
for d in data:
    unique.append(d)
    if d in unique:
        pass
print(unique)