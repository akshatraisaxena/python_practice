# Exercise 32. Dictionary of Squares (Mapping Logic)
# Practice Problem: Create a dictionary where the keys are numbers from 1 to 10 and the values 
# are the squares of those numbers (e.g., 2: 4, 3: 9).

dic ={}
for i in range(1,11):
    dic[i] = i**2
print(dic)

# Key-Value Assignment: The line dic[i] = i * i 
# creates a permanent link between the input number and its squared result within the dictionary structure.