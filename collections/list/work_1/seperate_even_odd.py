"""
Separate Even and Odd Digit Sum
For each number calculate even digit sum and odd digit sum.
Sample Input: [1234,5678,2468]

"""

numbers =  [1234,5678,2468]

for i in numbers:

    even_digit_sum = 0
    
    odd_digit_sum = 0

    for j in str(i):

        digit = int(j)

        if digit % 2 == 0:

            even_digit_sum += digit

        else:

            odd_digit_sum += digit

    print(i,"<= even digit sum =",even_digit_sum,"odd digit sum=",odd_digit_sum)