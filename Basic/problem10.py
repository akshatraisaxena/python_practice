"""
Exercise 10. Finding Extremes (Min/Max) in a List
Practice Problem: Given a list of integers, find and print both the largest and the 
smallest numbers.
"""
nums = [45, 2, 89, 12, 7]
# min = 0
# max = 0
# for n in nums :
#     if n < min:
#         min = n
#     if n > max :
#         max = n
# print(f"min is {min} and max is {max}")
largest = max(nums)
smallest = min(nums)

print(f"Largest: {largest}")
print(f"Smallest: {smallest}")