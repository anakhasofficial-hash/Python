"""
Create upper(text).
Sample Input: upper('PyTHon')
Expected Output: P T H

"""

def upper(text):

    new =" "

    for i in str(text):
        
        if i.isupper():

            new += i

    print(new)

upper("PyTHon")