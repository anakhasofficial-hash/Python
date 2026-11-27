# get the count of numbers which is divisible by 3 and 5

n = int(input("enter a number: "))

i = 1

count = 0

while i <= n:

    if i % 3 == 0 and i % 5 == 0:

        count += i

    i += 1

print(count)