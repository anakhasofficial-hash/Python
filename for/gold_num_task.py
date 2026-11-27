"""
A number is called a Gold Number if:

It is divisible by 3
It is not divisible by 5
The sum of its digits is even

Print all Gold Numbers from 1 to N.

"""

N = int(input("enter a number: "))

for i in range (1,N+1):

    digit_sum = 0

    for j in str(i):

        digit_sum += int(j)

    if i % 3 == 0 and i % 5 != 0 and digit_sum % 2 == 0:

        print (i)