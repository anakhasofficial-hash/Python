"""
 Print the frequency of every element in a list without using a dictionary.
Input:[2,3,2,4,3,2]

"""

num = [2,3,2,4,3,2]

lis = []

for i in num:

    if i not in lis:

        count = num.count(i)

        print(f"element{i} : frequency {count}")

        lis.append(i)
