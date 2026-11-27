# Q4

# Write a Python program to find the largest even digit in a given number.


num = int(input("enter a number: "))

largest_even = 0

while num > 0:

    digit = num % 10

    if digit % 2 == 0 and digit > largest_even:

        largest_even = digit

    num = num // 10

print(largest_even)

 