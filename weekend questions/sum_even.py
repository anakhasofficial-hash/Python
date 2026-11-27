"""
Find the sum of all even numbers between two given numbers.
Input: 10 20 Output: 90

"""

digit_sum = 0

for i in range(10,21):

    if i % 2 == 0:

        digit_sum += i

print(digit_sum)