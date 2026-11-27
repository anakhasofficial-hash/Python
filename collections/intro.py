"""
collections
-------------

assigning more than one values in a single variable.

types
-------

list,set,tuple,dictionary

List
------

items = ["hello",2,3.4,True,"hello"]

advantages
------------

hetrogeneous >> allows value with any datatypes
allows duplicate elements                   >> because of index position
order of the elements will be maintained    >> because of index position
list is iterable
list is mutable   >> we can modify an existing list.  >> pop(),append(),insert()
"""
#=======================================================================================================================

items = ["hello",2,3.4,True,"hello"]

for i in range(3):

    print(items)

name = "pythonpy"
name[0]

#=====================================================================================================================

numbers = [1,2,3,4,5,6,7,8]

lis = []    #  1.

print(list("python"))  #['p', 'y', 't', 'h', 'o', 'n']       2.


#======================================================================================================================

# methods
#---------

items = ["hello",2,3.4,True,"hello"]

items.append("python")  #>> to add an element to the end of the list.

items.insert(1,"ml")    #>> ["hello","ml",2,3.4,True,"hello"]

items.insert(-1,"dl")   #>> ["hello",2,3.4,True,"dl","hello"]
#  insert the element at the specific index position .
# (shifts subsequent items to the next position)
# in insert method we cannot insert a variable in the last position that can only do in append method.

items.clear()   # removes all the element and return the empty list.

items.pop()     # if there no value is given the default value of this method is -1 so the last item in the
                # list will be removed from the list and returns the last item.

items.pop(1)    # removes and return item at index given.

items.index("hello")    # returns the index of element where it first occurs.

items.count()   # returns the total number of occurence of an element given.

items.remove("hello")   # remove the given element from the first position where it occurs.


# funcional shortcuts
#---------------------

numbers = [1,2,3,4,5,6,7,8]

print(sum(numbers))   #  returns the sum of numbers from the iterable given.

print(max(numbers))    # returs the largest number from the iterable.

print(min(numbers))     # returns the smallest number from the iterable.

