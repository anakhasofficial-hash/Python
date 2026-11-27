# define a function to return "perfect" if number is perfect else return "not perfect"

def perfect(n):

    sum = 0

    for i in range (1,n):

        if n % i == 0:

            sum += i
    
    # if sum == n:
    #     return "perfect"
    # else:
    #     return "not perfect"
    
    return "perfect" if sum == n else "not perfect"

print(perfect(6))
