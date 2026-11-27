# delete an element from a given position (without pop() or remove())

num = [10,20,30,40,50]

position = 2

new = []

for i in range (len(num)):

    if i != position:

        new.append(num[i])

print(new)