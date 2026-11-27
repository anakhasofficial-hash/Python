"""
map(),filter(),reduce()
-----------------------

map()  - it applies the function in all the elements in the given iterable

filter() - keep only items from an iterable that meets a condition.
           function returns true or false for each item.
           result: an iterator of items where the function returned true.

reduce()  - combines all the items in an iterable into a single value.
            comes from functools

syntax
------

> map(funcion,iterable)

> filter(function,iterable)

> reduce() :(syntax)

  from functools import reduce

  reduce()

"""
#===============================================================================
# map()
#--------------------------------------------------------------------------------
# square of numbers

numbers = [1,2,3,4,5]

print(list(map(lambda a : a ** 2, numbers)))

#================================================================================
# print first charecter

word = ["arun","apple","python"]

print(list(map(lambda b : b[0],word)))

#=================================================================================

# length of words

word = ["arun","apple","python"]

print(list(map(lambda c :c[0] +str(len(c)),word)))

#=================================================================================
# filter()
#---------------------------------------------------------------------------------
# print even numbers

numbers = [1,2,3,4,5,6,7,8]

print(list(filter(lambda a : a % 2 == 0,numbers)))

#==================================================================================
# filter the numbers divisible by 3 in a range of 1 to 20

print(list(filter(lambda a : a % 3 == 0, range (1,21))))

#==================================================================================
# reduce()
#---------------------------------------------------------------------------------
# print sum of numbers

num = [1,2,3,4,5,6,7,8]

from functools import reduce

print(reduce(lambda a,b: a + b, num))

# a is the accumulated result so far.
# b is next item from the iterable.
# a = 1 ,b = 2
# a = 3 ,b = 3
# a = 6 ,b = 4

#===================================================================================
# nth fibanoki 
