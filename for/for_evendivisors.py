# wap to get the even proper divisors of a number enter by user

Num = int(input("enter a number: "))

for i in range (1,Num):

    if i % 2 == 0 and Num % i == 0:

        print (i)