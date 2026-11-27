"""
string
------

> order is maintained
> collection of charecters
> zero based index position
> string is iterable

index 012345..............

text = "python is a programming language"

text[1] # y

text[-1]# e

text[1:7]   # start (inclu) stop (exclu) # "ython "" 

print(text[::-1])   # reverse a string 

membership operator
-------------------

in     # not in

eg:   print("z" in text)   # true

======================================================================================================================

## wap to get the total number of charecters in the string

text = "python"

count = 0

for i in text:

   count += 1

print(count)

========================================================================================================================

methods
-------

text ="python"

text.upper()   # return all the charecters to uppercase

text.lower()   #  return all the charecters to lowercase

text.capitalize()   # return the string first letter in uppercase

text.count()    # return the total occurence of the charecter

text.index()   # return the index of the charecter where it is first occured


isalpha()    # returns if the string has atleast one charecter or all charecters are alphabetic letters
 
isalnum()   # returns if every charecter is either a letter or number

isdigit()    # returns if every charecter in the string is a digit

isnumeric()  # returns if every charecter in string represnt a numeric value

isupper()    # returns if all the letters in the string are capitalized

islower()    # returns if all the letters in the string are lowercase

endswith()   # returns if the string ends with the exact text provided

split()      #uses spaces, tabs, or newlines as separators.


"hello" + "world"  # helloworld     #concatenation - joining tow strings using "+" operator

"10" * "20"      # 1020

"hello" * 3      # hellohellohello

 """

