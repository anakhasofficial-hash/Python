# wap to get the sum of the digits in a number

number = int(input("enter a number: "))

sum = 0

while number > 0:

    digit = number % 10

    sum += digit

    number //= 10

print(sum)

