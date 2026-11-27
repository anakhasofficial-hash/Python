"""
 Find the first non-repeating element in a list.
Input:[2,3,4,2,3,5,6] Output:4

"""

num = [2,3,4,2,3,5,6]

lis = {}

for i in num:

    if num.count(i) == 1:

        print(i)

        break