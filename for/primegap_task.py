"""
Prime Gap

Task:
Print the difference between every pair of consecutive prime numbers from 1 to N.

"""

a = 7

for i in range (7,100):

    for j in range(2,i):

        if i % j == 0:

            break

    else:

        print(i - a)

        a = i 