# get the perfect numbers from the range of 1 to n

# eg : 6 >> 1+2+3(proper divisors) == 6

perfect = []

n = int(input("enter a number: "))

for i in range(1,n):
    
    total = 0

    for j in range(1,i):

        if i % j == 0:

            total += j

    if total == i:

        perfect.append(i)

print(perfect)

