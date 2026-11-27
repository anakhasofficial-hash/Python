#find sum of cubes from 1 to N

n = int(input("enter a number: "))

i = 1

sum = 0

while i <= n:

    sum += i ** 3

    i += 1

print(sum)

