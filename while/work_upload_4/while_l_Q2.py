# Q2

# Write a Python program to find the product of all odd digits in a given number.

num = int(input("enter a number : "))

product_odd = 1

while num > 0:

    digit = num % 10

    if digit % 2 != 0:

        product_odd *= digit

    num = num // 10

print(product_odd)

