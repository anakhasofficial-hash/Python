# wap to get the second largest from the lost of numbers

# numbers = [-11,-4,-2,-3,-7,-6,-5,-8]

# if numbers[0] > numbers[1]:

#     largest = numbers[0]

#     sec_largest = numbers[1]

# else:

#     largest = numbers[1]

#     sec_largest = numbers[0]

# for i in numbers:

#     if i > largest :

#         sec_largest = largest

#         largest = i

#     elif i > sec_largest and i < largest:

#         sec_largest = i

# print("second largest = ",sec_largest,"largest = ",largest)



num = [10, 25, 7, 40, 35]

firstnum = secondnum = 0  # start with very small numbers

for i in num:

    if i > firstnum:

        secondnum = firstnum   # update second largest

        firstnum = i           # update largest

    elif i > secondnum and i != firstnum:

        secondnum = i          # update second largest

print("Largest:", firstnum)

print("Second Largest:", secondnum)





# num =[10,25,7,40,35]

# firstnum = 0   #40

# secondnum = 0  # 25

# for i in num :

#     if secondnum < i :

#         secondnum = i 

#         if secondnum > firstnum :

#             (firstnum,secondnum) 
            
#             (secondnum,firstnum)

# print(secondnum)
