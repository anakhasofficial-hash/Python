# [1,2,3,4,5] >> [3,4,5,1,2]

num = [1,2,3,4,5]

for i in range(3):

    element = num.pop()

    num.insert(0,element)

print(num)