"""
Count the number of factors of a given number.
Sample Input: N = 36

"""

N = 36

count = 0

for i in range(1,N+1):

    if N % i == 0:
        
        count += 1

print(count)

 