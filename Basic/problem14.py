# Exercise 14. Substring Frequency Analysis
# Practice Problem: Write a program to find how many times the substring “Emma” appears in a given string.

str_x = "Emma is good developer. Emma is a writer"
count = 0
# print(str_x.count("Emma"))

for i in range(len(str_x) - 3):
    if str_x[i:i+4] == "Emma":
        count += 1

print(f"Emma appeared {count} times")