# shift all zeros to the end

numbers = [0,5,0,3,8,0,2]

n =[]

for i in numbers:

    if i != 0:

        n.append(i)

        numbers.remove(i)

for j in numbers:

    if j == 0:

        n.append(j)

print(n)