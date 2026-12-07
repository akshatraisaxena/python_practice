# Exercise 20. Nested Loops for Multiplication Tables
# Practice Problem: Print a multiplication table from 1 to 10 in a formatted grid.
rows = 10
for i in range(1,rows+1):
    for j in range(1,rows+1):
        print(i*j, end='\t')
    print("\n")