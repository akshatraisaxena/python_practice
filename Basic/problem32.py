# Exercise 37. Simple Countdown Timer
# Practice Problem: Create a countdown timer that starts from a given number
#  and counts down to zero using a while loop.
import time
num = int(input("Enter a number : "))

while num > 0:
    time.sleep(0.5)
    print(num)
    num -= 1
print("Hurreeee")
