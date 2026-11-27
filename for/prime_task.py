# print the prime numbers from 1000 to 100

for num in range(1000,99,-1):

    for i in range(2,num):

        if num % i == 0:

            break

    else:

        print(num)

        