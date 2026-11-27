"""
find the sum of odd numbers in a number
input : 58391    output : 17
"""

num = 58391

digit_sum = 0

for i in str(num):

    if int(i) % 2 != 0:

        digit_sum += int(i) 

print(digit_sum)