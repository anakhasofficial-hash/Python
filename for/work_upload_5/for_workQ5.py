"""
Find the sum of odd numbers from 1 to N.
Sample Input: N = 15

"""

N = 15

sum = 0

for i in range (1,N+1):

    if i % 2 != 0:

        sum += i

print(sum)

