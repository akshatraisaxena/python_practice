# Exercise 10. Vowel Counter
# Practice Problem: Write a program to count the total number of vowels (a, e, i, o, u) in a given string.
str1 = "Hello World"
vow = "aeiou"
new = str1.lower()
count = 0
for char in new:
    if char in vow:
        count += 1
print(f"vowel count : {count}")
