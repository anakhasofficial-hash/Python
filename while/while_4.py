# wap to get the factors of number n

# n = 8 # 1,2,4,8
# n = 10 # 1,2,5,10
# n = 100 # 1,2,5,10,20,25,50,100

n = int(input("enter a number: "))

i = 1

while (i <= n):

    if n % i == 0:

        print(i)

    i += 1
    