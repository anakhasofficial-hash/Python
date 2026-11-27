# Sum of Digits (4567->22)

def sum_digits(n):

    sum = 0

    for i in str(n):

        sum += int(i)

    return sum

print(sum_digits(4567))
