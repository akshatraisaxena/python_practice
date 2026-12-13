# Exercise 9. String characters balance test
# Practice Problem: Write a program to check if two strings are balanced. 
# For example, strings s1 and s2 are balanced if all the characters in s1 are present in s2. 
# The character’s position doesn’t matter.
def string_balance(s1,s2):
    s1 = s1.lower()
    s2= s2.lower()
    flag = True
    for char in s1:
        print(char, char in s2)
        if char in s2:
            continue
        else:
            flag = False
            break
    return flag

s1 = "yn"
s2 = "PyNative"
print("Is s1 and s2 balanced:", string_balance(s1, s2))

s1 = "ynf"
s2 = "PyNative"
print("Is s1 and s2 balanced:", string_balance(s1, s2))