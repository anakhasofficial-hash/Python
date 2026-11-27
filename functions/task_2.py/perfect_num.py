# Perfect Number (28->Perfect Number)

def is_perfect(n):

    for i in range(1,n):

        digit_sum = 0

        if n % i == 0:

            digit_sum += i
            
        return digit_sum == n

print("Perfect Number" if is_perfect(28) else "Not Perfect")
