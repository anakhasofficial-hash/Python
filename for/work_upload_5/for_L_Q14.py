"""
Find the smallest digit in a number.
Sample Input: N = 583926

"""

N = 583926

smallest = int(str(N))   # or 9

for i in str(N):

    digit = int(i)

    if digit < smallest:

        smallest = digit

print(smallest)