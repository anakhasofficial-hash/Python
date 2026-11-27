#  Find Armstrong Numbers in a List
# Given a list of numbers, print all Armstrong numbers.
# Sample Input: [153,123,370,456,407,500]

numbers = [153,123,370,456,407,500]

lis = []

for i in numbers:

    total = 0

    for j in str(i):
    
        total += int(j) ** len(str(i))

    if total == i:

        lis.append(i)

print(lis)



        

