"""
Exercise 9. Vowel Frequency Counter
Practice Problem: Write a program to count the total number of 
vowels (a, e, i, o, u) present in a given sentence.
"""
count = 0
sentence = "Learning Python is fun!"
v="aeiou"

for char in sentence:
    if char in v:
        count += 1
print(count)