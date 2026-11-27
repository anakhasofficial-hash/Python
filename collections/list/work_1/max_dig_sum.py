"""
Find Number with Maximum Digit Sum
Sample Input: [123,999,456,87]

"""
numbers = [123,999,456,87]

max_sum = 0

max_num = 0

for i in numbers:

    total = 0

    for j in str(i):

        total += int(j)

    print(i, "=> digit sum:", total)

    if total > max_sum:
        max_sum = total
        max_num = i

print("Number with maximum digit sum:", max_num, "(", max_sum, ")")