"""
Return statement
----------------

keyword used to send the value from the function to where the function is being called
In return statement the excecution is immediately exits the function
a return

"""

def factorial(n):

    fact = 1

    for i in range(1,n+1):

        fact *= i

        return fact
    
print(factorial(5))


