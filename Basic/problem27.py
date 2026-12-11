# Exercise 31. Print Alternate Prime Numbers
# Practice Problem: Write a program to find all prime numbers up to 20, 
# but only print every second (alternate) prime number found.
prime = []
for num in range(2,21):
    for i in range (2, int(num**0.5)+1):
        if num%i == 0:
            break
    else:
         prime.append(num)
print(prime[::2])
