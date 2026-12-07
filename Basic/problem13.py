# Exercise 13. Filtering Lists with Conditional Logic
# Practice Problem: Iterate through a given list of numbers and print only
# those numbers which are divisible by 5.
num_list = [10, 20, 33, 46, 55]

def filter(list):
    result = [ ]
    for i in list:
        if i%5 == 0:
            result.append(i)
    print(result)

filter(num_list)
