# define a function to return "prime " if the number is prime else "not prime"


def is_prime(num):

    for i in range (2,num):

        if num % i != 0:

            return "prime"

        else:

            return "not prime"