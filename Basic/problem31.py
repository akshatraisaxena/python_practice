# Exercise 36. Capitalize First Letter (Title Case)
# Practice Problem: Write a program to capitalize the first letter of each word in a given string 
# without using the built-in .title() method.
text = "hello world from python"
words = text.split()
output = []
for word in words:
     output.append(word.capitalize())
result = " ".join(output)
print(result)

# .split(): By default, this breaks a string into a list wherever there is a space. "hello world" becomes ["hello", "world"].
# .capitalize(): This method turns the first character of a string to uppercase and the rest to lowercase.
# " ".join(): This is the inverse of split. It takes a list and glues the items together using the string it is called on (in this case, a space) as the adhesive.