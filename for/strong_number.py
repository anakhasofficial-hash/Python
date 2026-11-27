# the sum of factorial of each digits in a number equal to the input number then it is a strong number

number = int(input("enter a number: "))# 145

sum = 0

for num in str(number):# 1   4    5

    fact = 1

    for j in range (1,int(num)+ 1): 

        fact *= j # 1   4*3*2*1     5*4*3*2*1

    sum += fact #1+24+120

print(f"strong number" if sum == number else "not strong number")# 145 == 145

