"""
Find the sum of even numbers from 1 to N.
Sample Input: N = 20

"""

N = 20

sum = 0

for i in range (1,N+1):

    if i % 2 == 0:

        sum += i

print(sum)