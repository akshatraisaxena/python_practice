'''
Exercise 6. Calculating Factorial with a Loop
Practice Problem: Write a program that calculates the factorial of 
a given number (e.g., 5!) using a for loop.
'''
fact = 1
num = int(input("Number : "))
for n in range(1,num + 1):
    fact = fact * n
print(f"The factorial of {num} is {fact}")