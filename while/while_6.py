# wap to get the sum of even numbers upto n

n = int(input("enter a number: "))

i = 2

sum = 0

while i <= n:

    if i % 2 == 0:

        sum += i

    i += 1

print(sum)

