"""
Docstring for problem3

If an Internet cafe charges NGN300 for the first hour, and NGN200 for every additional hour,
Write a program that:
- asks the customer how many hours they have used
- calculate how much they will pay in total
"""
"""
Program to calculate Internet cafe charges.

Charges:
- NGN 300 for the first hour
- NGN 200 for every additional hour
"""

hours_used = int(input("Enter the number of hours used: "))

if hours_used <= 0:
    total_cost = 0
elif hours_used == 1:
    total_cost = 300
else:
    total_cost = 300 + (hours_used - 1) * 200

print(f"Total amount to pay: NGN{total_cost}")
