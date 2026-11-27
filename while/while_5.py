# wap to get the sum of the number which is divisible by 3 upto n

n = int(input("enter a number: "))


i = 1

sum = 0

while (i <= n):

    if i % 3 == 0:

        sum += i

    i += 1

print(sum)
