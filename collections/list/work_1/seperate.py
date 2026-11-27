"""
Split a Mixed List into Three Lists (Use type())
Use type() to separate integers, strings, and special-character strings.
Sample Input: [10,'python','@',20,'#','AI','$',15]

"""

elements = [10,'python','@',20,'#','AI','$',15]

integer = []

string = []

special = []

for i in elements:

    if type(i) == int:

        integer.append(i)

    elif type(i) == str:

        if i.isalpha():

            string.append(i)

        else :

            special.append(i)

print(integer,string,special)