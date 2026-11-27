"""
decision making
---------------

Decision making in programming means choosing between different actions based on conditions.

A condition is usually an expression that evaluates to true or false

If : tests a condition (if condition true the block executes)

else : run when the if condition is false 

"""
 
# wap to get the two numbers and print the largest number

# if condition
#     statement
# else
#     statement


number_1 = int (input("enter the number : "))

number_2 = int (input("enter the number : "))

if number_1 > number_2:
    
    print(f"{number_1} is largest")

else:
    
    print(f"{number_2} is largest")
