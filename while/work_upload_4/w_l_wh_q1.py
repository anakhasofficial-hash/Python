# Q1

# count numbers divisible by both 2 and 7 from 1 to n

n = int(input("enter a number: "))

i = 1

count = 0

while i <= n:

    if i % 2 == 0 and i % 7 == 0:

        count += 1

    i += 1

print (count)

