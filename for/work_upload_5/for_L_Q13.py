"""
Find the largest digit in a number.
Sample Input: N = 583926

"""

N = 583926

largest = 0

for i in str(N):

    digit = int(i)

    if digit > largest:

        largest = digit

print(largest)

    