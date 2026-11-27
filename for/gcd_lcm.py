# wap to find the GCD and LCM of two numbers enter by user

"""
GCD(12,18) = 6
factors of 12 are 1,2,3,6,9,12
factors of 18 are 1,2,3,6,18
common factors are 1,2,3,6
highest is 6
"""

a = int(input("enter a number: "))

b = int(input ("enter a number: "))

for i in range(1,max(a,b)+1):

    if a % i == 0 and b % i == 0:

        gcd = i

print("gcd= ",gcd)

print("lcm = ",a * b // gcd)

# fibenoki reccursive function