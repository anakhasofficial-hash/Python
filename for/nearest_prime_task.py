"""
Nearest Prime Number

Task:
Given a number N, print the first prime number greater than N.
N = 20

"""

N = 20

for i in range(N,100):

    for j in range (2,i):
        
        if i % j == 0:
            
            break

    else:

        print(i)

        break



    

