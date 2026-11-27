"""
Print all factors of a given number.
Sample Input: N = 24

"""

N = 24

for i in range(1,N+1):

    if N % i == 0:

        print(i)