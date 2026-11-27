# print twin prime number in a range of 1 to 100
last = 0

for i in range(1,100+1):

    for j in range(2,i):

        if i % j == 0:

            break

    else:

        if i - last == 2:

            print(i,last)

        last = i