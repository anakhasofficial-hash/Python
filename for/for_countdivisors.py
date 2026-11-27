# wap to get the total count of divisors of the number enter by user

num = int(input("enter a number: "))

count = 0

for i in range (1,num+1):

    if num % i == 0:

        count += 1

print(count)

