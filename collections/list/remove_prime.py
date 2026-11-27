# wap to remove the prime number (number should be above 1) from the given list.

number = [1,2,3,4,5,6,7,8,9,10]

for i in number.copy():

    if i > 1:

        for j in range (2,i):

            if i % j == 0:

                break

        else:
            
            number.remove(i)

print(number)