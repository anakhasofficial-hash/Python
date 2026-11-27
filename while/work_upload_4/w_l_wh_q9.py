# find the difference between sum of even and odd numbers from 1 to n

n = int(input("enter a number: "))

i = 1

sum_even = 0

sum_odd = 0

while i <= n:

    if i % 2 == 0:

        sum_even += i

    else:

        sum_odd += i

    difference = sum_even - sum_odd

    i += 1

print(difference)