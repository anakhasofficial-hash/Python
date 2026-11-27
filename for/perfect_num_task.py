# wap to get the perfect number from 1000 to 100

for i in range(1000,100,-1):

    sum = 0

    for j in range(1,i):

        if i % j == 0:

            sum += j

    if sum == i:

        print(i)
