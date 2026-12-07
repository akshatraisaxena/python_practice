# Exercise 19. Multi-Tiered Income Tax Calculation
# Practice Problem: Calculate income tax for a given income based on these rules:

# First $10,000: 0% tax
# Next $10,000: 10% tax
# Remaining income: 20% tax
income = 45000
tax = 0
if income <= 10000:
    tax = 0
if income <= 20000:
    tax = (income - 10000) * 10/100
else:
    tax = 0+(10000 * 10/100)
    tax += (income-20000) * 20/100
print(f"total tax : {tax}")