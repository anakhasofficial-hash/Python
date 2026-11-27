# print all numbers between 1 and N whose digits add up to 10

N = int(input("enter a number: "))

for i in range (1,N):

    sum = 0

    for j in str (i):
        
        sum += int(j)

    if sum == 10:
        
        print(i)




