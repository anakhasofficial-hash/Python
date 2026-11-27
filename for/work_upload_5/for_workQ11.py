"""
Find the sum of all factors of a given number.
Sample Input: N = 36

"""

N = 36

sum = 0

for i in range(1,N+1):

    if N % i == 0:

        sum += i

print(sum)

