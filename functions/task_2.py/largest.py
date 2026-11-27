# Largest of 3 numbers (10,45,22->45)

def largest(a, b, c):

    if a > b and a > c:

        return a
    
    elif b > a and b > c:

        return b
    
    else:

        return c

print(largest(10, 45, 22))
