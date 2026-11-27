"""
 Count Different Types of Elements (Use type())
Given a mixed list, use type() to identify each element. If it is a string, further classify it
using isalpha(), isdigit(), or special character checks. Count alphabets, digits, and
special characters.
Sample Input: ['A','5','@','b','9','#','Z']

"""

elements = ['A','5','@','b','9','#','Z']

alphabets = digits = specials = 0

for i in elements:

    if type(i) == str:   # check type
   
        if i.isalpha():

            alphabets += 1

        elif i.isdigit():

            digits += 1

        else:

            specials += 1

print("Alphabets:", alphabets)

print("Digits:", digits)

print("Special Characters:", specials)


