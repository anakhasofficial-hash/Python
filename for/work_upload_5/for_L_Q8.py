"""
Find the product of digits of a number.
Sample Input: N = 234

"""

N = 234

product = 1

for i in str(N):

    product *= int(i)

print(product)

