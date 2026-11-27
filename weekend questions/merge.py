"""
 Merge two lists without duplicates.
list1=[1,2,3,4], list2=[3,4,5,6] Output:[1,2,3,4,5,6]

"""
list1 = [1,2,3,4]

list2 = [3,4,5,6]

for i in list2:

    if i not in list1:

        list1.append(i)

print(list1)