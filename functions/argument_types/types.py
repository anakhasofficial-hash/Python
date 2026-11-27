# Argument types

def details(name,place,role = "testing"):


# Positional argument 

#> The arguments u need to passed in the correct sequential order 
#> the first argument pass to the first parameter and so on

    details("kochi","arun","dev")


# keyword argument

#> we can specify the argument by using the parameter name along with the value
#  (name = value ) and the order no longer matters 

    details(place = "kochi",name ="arun",role = "dev")


# default argument

#> we can assign the default values to the parameter when defining the function
#> if the caller doesn't provide the argument from that parameter the default value will be used

#======================================================================================================================

"""
*args
-----

> allow a function to accept a variable number of positional arguments during each function call

> *args collects extra positional arguments into a tuple.

"""

# def sum_num(*nums):

#     print(nums)  # nums = (1,2,3,4,5)

#     return sum(nums)

# print(sum_num(2,5))

# print(sum_num(1,2,3,4,5))

#============================================================================================================================

"""

**kwargs
--------

> allow a function to accept a variable number of keyword argument during each function call.

> #args collects extra keyword positional arguments into a dictionary
"""

def sum_num(**kwargs):

    print(kwargs)  

print(sum_num(a = 2,b = 3,c = 4))

#===============================================================================================================================

