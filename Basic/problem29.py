# Exercise 33. Character Replacer (Data Sanitization)
# Practice Problem: Ask the user for a sentence. 
# Replace every empty space in that sentence with an underscore (_) and print the final result.
sentence = input("Enter a sentence : ")
new_sentence = sentence.replace(" ", "_")
print(new_sentence)