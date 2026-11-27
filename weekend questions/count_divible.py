"""
count how many digits are divisible by 3
input: 123456789   output: 3

"""

num = 123456789

count = 0

for i in str(num):

    if int(i) % 3 == 0:

        count += 1

print(count)