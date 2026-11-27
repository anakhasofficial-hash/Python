"""
Antimorphic numbers

a number whose square ends with the exact same digits as the number itself

5     5**2      25
6     6**2      36
25    25**2     625

"""

n = 25

length = len(str(n))

square = n ** 2

if square % 10 ** length == n:

    print("antimorphic")

else:

    print("not antimorphic")

print(5 ** 2)