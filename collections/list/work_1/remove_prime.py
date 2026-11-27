"""
Remove All Prime Numbers
Remove every prime number from the list.
Sample Input: [12,5,18,7,21,13,30]
"""

number = [12,5,18,7,21,13,30]

lis = []

for i in number.copy():

    for j in range(2,i):

        if i % j == 0:

            if i not in lis:

                lis.append(i)

print(lis)

#             break

#     else:

#         number.remove(i)

# print(number)






