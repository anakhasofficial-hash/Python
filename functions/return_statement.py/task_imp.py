"""
write a python program to reverse all charecter in a given string that appears before the first occurence of a "p"

the p should not be reversed . If the charecter is not found, the entire string shounld be reversed.

"hellopython"

"ollehpython"
"""

text = "hellopython"

for i in text:

    if i == "p":

        print(text[0:text.index(i)][::-1]+text[text.index(i)::])

        break

else:

    print(text[::-1])

        

