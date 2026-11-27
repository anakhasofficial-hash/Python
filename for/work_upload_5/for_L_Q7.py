"""
Find the sum of digits of a number.
Sample Input: N = 5839

"""

N = 5839

sum = 0

for i in str(N):

    sum += int(i)

print(sum)