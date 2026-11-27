"""
Recursive function
------------------

> its the another technique in with a function call the same function itself in the function body.

"""

def factorial(n):

    if n == 0 or n==1:

        return 1
    
    else:

        return n * factorial(n-1)
    
print(factorial(3))