# 1)Write a Python program that asks the user to input three numbers. Based on the input, perform the following tasks:**



# If the sum of the three numbers is greater than 100, print their product.**

# If the sum is between 50 and 100 (inclusive), print their average.**

# If the sum is less than 50, check if any of the numbers is divisible by 5. If true, print the smallest number among them.**

#  If none of the numbers is divisible by 5, print the largest number.**

num = []

for i in range(3):

    n = int(input("enter a number : "))

    num.append(n)

total = sum(num)

if total > 100:

    product = 1

    for j in num:

        product *= j

    print(product)

elif total >= 50 and total <= 100:

    avg = total/len(num)

    print(avg)

elif total < 50:

    new = []

    for n in num:

        if n % 5 == 0:

            new.append(n)

    if len(new) > 0:

        print(min(num))

    else:

        print(max(num))

    