# Exercise 7. Split a string on hyphens
# Practice Problem: Write a program to split a given string on hyphens and display each substring.
str1 = "Emma-is-a-data-scientist"
words = str1.split("-")
for word in words:
    print(word)

# str1.split("-"): This method breaks the string at every occurrence of the hyphen and returns a List of strings.
