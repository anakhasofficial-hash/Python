"""
Dictionary
----------

n = {}

n = dict()
  
list_items = ["suku","chennai"]

items = {"name":"suku","place":"chennai"}

> In dictionary we cannot enter values directy  
> values should be in key: value pairs
> iterable
> without a key we cannot take a value from the dictionary
> There is no index positioning.Instead of that there is key so we have to enter the vaues to key to get the value
> it is mutable
> duplicate keys are not allowed
> keys shoud be in str or int

"""

items = {"name":"suku","place":"chennai"}

items["course"] = "python"  # if their is a key already in the items it will update the key or there is no key in this it 
                            # will add to the items

# it checks whether the key is exist if so it update the value else it add a new key value pair

"""
Methods
-------

items.clear()     - remove all the element and return the empty set
items.pop("name") - it remove and return the value of the key given 
items.keys()      - return all the keys in a collection
items.values()    - return all the values in a collection
items.get("name") - return the value of the key given   (it is better than(26)) if the key didn't exist in the items it will 
                    the output will be none and execute the next line.
items.items()     # [("name","suku","place","chennai")]
"""