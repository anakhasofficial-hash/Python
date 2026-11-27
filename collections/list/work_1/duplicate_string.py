"""
Remove Duplicate Strings (Ignore Case)
Sample Input: ['Python','java','PYTHON','Java','C','c']

"""
elements = ['Python','java','PYTHON','Java','C','c']

lis = []

for i in elements:

    lower_i = i.lower()

    if lower_i not in lis:

        lis.append(lower_i)

print(lis)