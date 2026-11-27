"""
    Tuple
    ------

items = ["hello",1,True,"python",1]

features
--------

> hetrogeneous
> duplicates allows
> order maintained
> index position
> immutable(we cannot modify the tuple object)

methods
-------

count() - returns the total number of occurance of elements in tuple.

index() - returns the index position of the element where it first occurs.
"""

# add a new element to the end of the tuple

items = ["hello",1,True,"python",1]

result = list(items)

result.append("ml")

print(tuple(result))  # ('hello', 1, True, 'python', 1, 'ml')


"""
if we insret an element in a tuple that will not considered as tuple as it type only if we put a comma beside an element 
that will be considered as tupke
"""
n = [1]
print(type(n))

item = ("hello",) # assigning a single vanlue in a tuple need to put comma afterwards 
print(type(item))