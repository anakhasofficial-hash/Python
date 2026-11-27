#Write a Python program that asks the user to input a positive integer. 
# The program should calculate the sum of the digits of the number using a while loop.**

#  Additionally, if the sum of the digits is an even number, print "Sum is Even"; otherwise, print "Sum is Odd."**

num = int(input("enter a positive number: "))

while num <= 0:

    num = int(input("enter a positive number: "))

total = 0

while num > 0:

    digit = num % 10

    total += digit

    num = num // 10

print("sum of the digit is ",total)

if total % 2 == 0:

    print("Sum is Even")


else:

    print("Sum is Odd")
    