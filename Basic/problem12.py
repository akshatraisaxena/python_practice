"""
Exercise 12. List Comparison and Boolean Logic
Practice Problem: Write a function to return True if the first and last number of a given
list is the same. If the numbers are different, return False.
"""
numbers_x = [10, 20, 30, 40, 10]
numbers_y = [75, 65, 35, 75, 30]

def same(chai):
    if chai[0] == chai[-1]:
        return True
    else:
        return False

print(same(numbers_x))
print(same(numbers_y))