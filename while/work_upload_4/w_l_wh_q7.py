# find the product of numbers from 1 to n

n = int(input("enter a number: "))

i = 1

product = 1

while i <= n:

    product *= i

    i += 1

print(product)

