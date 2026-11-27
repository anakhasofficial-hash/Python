"""
Find the factorial of a number using a for loop.
Input: 5 Output: 120

"""

num = 5

fact = 1

for i in range(1,num+1):

    fact *= i

print(fact)