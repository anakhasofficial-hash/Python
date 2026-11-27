# find the sum of squares from 1 to n

n = int(input("enter a number: ")) 

i = 1

sum = 0

while i <= n:

    sum += i ** 2 

    i += 1

print(sum)

