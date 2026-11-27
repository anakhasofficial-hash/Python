# Count how many prime numbers are present between 1 and N.

n = int(input("enter anumber: "))

count = 0

for i in range (1,n):

    for j in range(2,i):

        if i % j == 0:

            break

    else:

        count += 1

print(count)
