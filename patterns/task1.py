# patterns

"""
*
*
*
*
*
"""

for i in range(1,6):

    print("*")


"""
*****

"""

for i in range(1,6):

    print("*",end =" ")

print()



"""
12345
12345
12345
12345
12345

"""

for i in range(1,6):   # i = 2 determines the number of rows

    for j in range(1,6): # j =1 determines the number of columns and to end parameters keeps the element in same line

        print(j,end = " ")

    print() # after each inner loop need to get a new line


# reverse



for i in range(1,6):
    
    for j in range(5,0,-1):

        print(j,end=" ")

    print()

