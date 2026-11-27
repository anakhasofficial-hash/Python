"""
Count the even digits in a number.
Sample Input: N = 98765432

"""

N = 98765432

count = 0

for i in str(N):

    digit = int(i)

    if digit % 2 == 0:
        
        count += 1

print(count)
