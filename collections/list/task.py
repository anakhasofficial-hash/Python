# merge these two list without duplicates

list_1 = [1,2,3,4,5]
list_2 = [4,5,6,7,8]

for i in list_2:

    if i not in list_1:

        list_1.append(i)

print(list_1)

