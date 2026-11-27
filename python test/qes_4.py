# Write a Python program that takes a positive integer as input and performs the following tasks:**

# 	Reverse the digits of the number.**

# 	If the reversed number is greater than 500, print "Reversed Number is Greater than 500".**

# 	If the reversed number ends with 0, print "Reversed Number Ends with 0".**

# 	If none of these conditions are met, print "Reversed Number does not meet any condition".**

n = int(input("enter a number: "))

while n < 0:

    n = int(input("enter a number: "))

reverse = 0

while n > 0:

    digit = n % 10

    reverse = reverse * 10 + digit

    n = n // 10

if reverse > 500:

    print("reversed number is greater than 500")

elif reverse % 10 == 0:

    print("reversed number is end with 0")

else:

    print("reversed number does not meet the condition")