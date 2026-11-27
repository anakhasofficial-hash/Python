# find the largest digit in a number
# input = 294816    output = 9

n = 294816

largest = 0

for i in str(n):

    if int(i) >= largest:

        largest = int(i)

print(largest)