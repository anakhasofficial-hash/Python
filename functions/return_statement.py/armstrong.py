# define a function to get the armstrong number from 100 to 1000

def armstrong(n):
    num = n
    total = 0
    length = len(str(n))

    while n > 0:

        digit = n % 10

        total += digit ** length

        n //= 10

    if num == total:

        return num
        
    else:

        return "not armstrong"

for i in range(100,1001):

    print(armstrong(i))


