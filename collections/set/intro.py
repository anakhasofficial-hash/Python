"""
Set
---- 

n = {}   dictionary

n = {1,"hello",True}   set

n = set()    to define a empty set


> hetrogeneous
> iterable
> order does not maintained   
> does not allows duplicate   - because their is no index
> mutable  - can be modified 

n = {1,"hello",True,"hello","python"}

print(n)     # {'hello',1,'python'} #

In this True element is machine considered as 1 and duplicate does not allows so it displays one.


methods
-------

n.add()    - add a new element to the existing set
n.clear()  - clear all the elements and return the empty set
n.pop()    - remove and return a random member from the set
n.remove() - used to remove element from the set

element_1 = {1,2,3,4,5}
element_2 = {4,5,6,7,8}
(we can add more than one set in it)
element_1.union(element_2)   # (1,2,3,4,5,6,7,8) - returns the all elements from both sets in a new set
element_1.intersection(element_2)  #(4,5)   - returns common elements in both sets
element_1.difference(element_2)  # (1,2,3)  - returns the element which is being in element_1 and not in element_2

If (.)-is  in the front of a function the output will be boolean

num_1 = {1,2,3,4,5,6}
num_2 = {3,4,5}

num_1.issuperset(num_2) - returns true because all numbers in num_2 are in num_1
num_1.issubset(num_2)   - returns False because num_1 not being subset of num_2


nums = [1,2,3,2,1,1,3,4,5]

print(list(set(nums)))  # [1,2,3,4,5]   remove duplicates

"""