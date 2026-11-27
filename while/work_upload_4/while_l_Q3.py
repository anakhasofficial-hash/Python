# Q3

# Write a Python program to count the digits that are divisible by 3

num = int(input("enter a number: "))

count = 0

while num > 0:

    digit = num % 10

    if digit % 3 == 0:
        
        count += 1

    num = num // 10

print(f"{count} numbers are divisible by 3")

