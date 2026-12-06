"""
Practice Problem: Iterate through the first 10 numbers (0–9).
In each iteration, print the current number, the previous number, and their sum.
"""
previous_num = 0
current_num = 0
sum = 0
for i in range(10):
    current_num = i 
    sum = previous_num + i
    print(f"Current : {current_num} , Previous : {previous_num},Sum is : {sum} ")
    previous_num = i 
