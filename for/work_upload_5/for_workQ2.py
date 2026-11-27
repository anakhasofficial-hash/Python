"""
Count numbers divisible by 7 from 1 to N.
Sample Input: N = 100

"""

N = 100

count = 0

for i in range(1,N+1):
    
        if i % 7 == 0 :
              
              count += 1

print(count)