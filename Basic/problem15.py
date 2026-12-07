"""
Exercise 15. Nested Loops for Pattern Generation
Practice Problem: Print the following pattern where each row contains a number repeated a s
pecific number of times based on its value.
"""
rows = 6
for i in range(rows):
    for j in range(i):
        print(i, end='')
    print('')