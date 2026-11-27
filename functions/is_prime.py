# define a function to check the given number is prime or not

def is_prime(num_1):
    for i in (2,num_1):
        if num_1 % i != 0:
            print("prime")
            break
    else:
        print("not prime")


for i in range(10):

    n = int(input("enter a number:"))
    
    
is_prime(7)