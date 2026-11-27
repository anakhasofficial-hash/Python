"""
Print numbers divisible by both 3 and 5.
Sample Input: N = 50

"""
N = 50

for i in range(1,N+1):

    if i % 3 == 0 and i % 5 == 0 :

        print(i)


