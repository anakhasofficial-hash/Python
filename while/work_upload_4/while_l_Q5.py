# Q5

# Write a Python program to find the difference between the sum of even digits and the sum of odd digits.

num = int(input("enter a number: "))

sum_even = 0

sum_odd = 0

while num > 0:

    digit = num % 10

    if digit % 2 == 0:

        sum_even += digit

    else:

        sum_odd += digit

    num = num // 10

difference = sum_even - sum_odd

print(difference)

