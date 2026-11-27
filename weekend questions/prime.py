# Print all prime numbers between 1 and N.
# Sample Input: 20
# Sample Output: 2 3 5 7 11 13 17 19

num = 20

for i in range (2,num):

    for j in range(2,i):

        if i % j == 0:

            break

    else:

        print(i)