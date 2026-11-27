# wap to get the count of the digits in the number enter by user

num = int(input("enter a number: ")) 

count = 0

while num > 0:

    digit= num % 10

    count += 1

    num = num // 10

print(f"the total count is {count}")


