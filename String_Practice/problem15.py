# Exercise 15. String Partitioning
# Practice Problem: Use the .partition() method to split a string into three parts: the part before a separator, 
# the separator itself, and the part after it.
# Exercise Purpose: .split() is great for breaking a string into many pieces. .partition() is a specialized tool that 
# always returns a 3-tuple. It is especially useful for parsing data like email addresses or key-value pairs where the 
# separator needs to be preserved or accounted for.
str1 = "username@company.com"
sep = "@"
res = str1.partition(sep)
print(res)