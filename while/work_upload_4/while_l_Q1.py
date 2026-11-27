# Q1

# Write a Python program to find the sum of all even digits in a given number

num = int(input("enter a number: "))

sum_even = 0

while num > 0:

    digit = num % 10

    if digit % 2 == 0:

        sum_even += digit

    num = num // 10

print(sum_even)