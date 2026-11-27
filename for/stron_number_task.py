# wap to print the strong number in a range of 10 to 1000

for i in range (10,1000):

    sum = 0

    for j in str(i):

        fact = 1

        for num in range(1,int(j)+1):
            
            fact *= num

        sum += fact

    if sum == i:

        print(i)




