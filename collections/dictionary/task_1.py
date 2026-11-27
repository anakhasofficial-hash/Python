

def dictionary(keys,values):

    keys = ["name","place","course"]

    values = ["arun","kochi","python"]

    elements = {}
    
    for i in range(len(keys)):

        elements[keys[i]] = values[i]

    return elements

print(dictionary("keys","values"))
