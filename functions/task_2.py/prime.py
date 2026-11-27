# Check Prime (29->Prime Number)

def is_prime(n):

    for i in range(2,n):

        if n % i == 0:

            return False
        
    return True

print("Prime Number" if is_prime(29) else "Not Prime")
