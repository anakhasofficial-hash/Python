"""
List coprehension
-----------------

is a short and clear way to clear a list in python.
a concise, one-line syntax in Python used to create new lists from existing iterables like lists, tuples, or ranges

syntax:
------

[new_item for item in a iterable]

"""#=======================================================================================

# squareb of number

number = [1,2,3,4,5]

print([i**2 for i in number])

# new = []
# for i in number:
#   new.append(i**2)
#print(new)
#============================================================================================

# print even number

number = [1,2,3,4,5]

print([i for i in number if i % 2 == 0])

#==========================================================================================

# get the square of numbers which are divisible by 3 from 1 to 20

print([i**2 for i in range(1,21) if i % 3 == 0])

#===========================================================================================

# get the word which are starting with letter "a"

words = ["apple","arun","banana","cherry"]

print([i for i in words if i[0] == "a"])

#================================================================================================

# return a list of words which have length above 5 from the given string

words = ["apple","arun","banana","cherry","java","python"]

print([i for i in words if len(i) > 5])

#==================================================================================================

# capitalize first word

words = ["apple","arun","banana","cherry"]

print([i.capitalize() for i in words])

#===================================================================================================

