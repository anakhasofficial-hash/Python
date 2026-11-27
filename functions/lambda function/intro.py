""""
Lambda function
---------------

> It is a anonymous function(function has no name)
> We can wirte a funcion in one line
> only single expression can be given 

Syntax
------

lambda args : expression

"""

#===================================================================================

# define a function to get the sum of two numbers

result = lambda num_1,num_2,num_3 : (num_1 + num_2) * num_3

print(result(3,4,2))

#====================================================================================

# write a lambda that returns the larger of two numbers

result = lambda num_1,num_2 : num_1 if num_1 > num_2 else num_2

print(result(3,4))

#=====================================================================================

# define a lambda function to return the number divisible by 3 from the given list
 
numbers = [3,5,2,6,7,9,12,15,11]

result = lambda nums : [i for i in nums if i % 3 == 0]

print(result(numbers))

#======================================================================================

# define a lambda to find number odd or even

numbers = [1,2,3,4,5]

result = lambda num : ["even" if i % 2 == 0 else "odd" for i in num]

print(result(numbers))

#=======================================================================================

# define the function to return the reverse of each words in a list

words = ["apple","arun","python"]

result = lambda word: [i[::-1] for i in word]

print(result(words))

#========================================================================================

# define a lambda function to return positive negative or zero for a given number

result = lambda numb : "positive" if  numb > 0 else ("negative" if numb < 0 else "zero")

print(result(0))

#=========================================================================================