"""
Exercise 16. Numerical Palindrome Check
Practice Problem: Write a program to check if a given number is a palindrome 
(reads the same forwards and backwards).
"""
num = input("Enter number : ")
forward = num
backward = num[::-1]
if forward == backward:
    print("pallindorme")
else:
    print("not pallindrome")