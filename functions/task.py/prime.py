"""
Create is_prime(n).
Sample Input: is_prime(17)
Expected Output: Prime

"""

def is_prime(n):

    for i in (2,n):

        if n % i == 0:

            print("not prime")

            break

        else:

            print("prime")

            break

is_prime(17)