# . Find the common elements between two lists without using set()

lis_1 = [1,2,3,4,5]

lis_2 = [4,5,6,7,8]

lis = []

for i in lis_1:

    if i in lis_2:

        if i not in lis:

            lis.append(i)

print(lis)

