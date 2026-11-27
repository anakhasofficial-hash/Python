# wap to get the factorial of a number

# number = 5  # 1*2*3*4*5
# number = 3  # 1*2*3

number = int(input("enter a number: "))

fact = 1

for i in range(1,number + 1):

    fact *= i

print(fact)


# while loop

number = int(input("enter a number"))

i = 1

fact = 1

while i <= number:

    fact *= i

    i += 1

print(fact)