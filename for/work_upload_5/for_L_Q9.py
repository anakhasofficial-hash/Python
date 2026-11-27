"""
Find the sum of even digits in a number.
Sample Input: N = 864521

"""

N = 864521

sum = 0

for i in str(N):

    digit = int(i)

    if digit % 2 == 0:

        sum += digit

print(sum)

