"""
Find the reverse of a number using while.
Input:12345 Output:54321

"""
num = 12345

reverse = 0

while num > 0:

    digit = num % 10

    reverse = reverse * 10 + digit

    num //= 10

print(reverse)