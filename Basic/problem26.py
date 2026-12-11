# Exercise 30. Word Frequency Counter (The Histogram)
# Practice Problem: Write a program that counts how many times each word appears 
# in a given paragraph and stores these counts in a dictionary.
text = "apple banana apple cherry banana apple"
words = text.split()
output = {}
for i in words:
    if i  in output:
        output[i] += 1
    else:
        output[i] = 1
print(output)

# Incrementing Values: By using the word as a key and the count as a value, we create a high-speed lookup table of the paragraph’s content.