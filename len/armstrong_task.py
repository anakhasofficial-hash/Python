# find armstrong number between 1 to n

n = int(input("enter a number: "))

for i in range(1,n):

    length = len(str(i))

    sum = 0

    for j in str(i):

        sum += int(j) ** length

    if sum == i:

        print(i)


