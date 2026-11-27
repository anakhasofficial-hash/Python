"""
File handling
-------------

Technique used to create a new file

read a file, write a file, delete a file using open() function.

The different mode in file handling are :

read   >>>    "r"
write  >>>    "w"
append >>>    "a"

default mode is read mode

Syntax 
------

read mode  =  open(filename/filepath,mode)   # if it is a file itself type the file name or it is a file in the folder type filepath
write mode =  open(filename/filepath,mode)
append mode = open(filename/filepath,mode)

> In read mode if the file doesn't exists it will raise a filenotfounderror exception

> In write mode if the file is existing in write mode it will overwrite the whole content.
  If the file is not existing will create a new file write the content.

> Append mode is used to add a new content without overwrite the existing data. 

==============================================================================================================================

read mode  ("r")
----------------
"""


file = open("C:/Users/Anakha/OneDrive/Desktop/Python works/file handling/new.txt","r")  # make it forward slash

result = file.read()

print(result)

#=============================================================================================================================

file = open("lcm.py","r")

result = file.read()

print(result)

#===============================================================================================================================
"""
 write mode  ("w")
 -----------------
"""
file = open("sample_1.py","w")

file.write("hello world")

file.close()

#================================================================================================================================
"""
append mode  ("a")
------------------
"""
file = open("sample_1.py","a")

file.write("hello world")

file.close()

#================================================================================================================================
"""
with (keyword)
--------------

"with" used to close the file each time automatically

"""

with open("sample_1.py","r") as file:

    print(file.read())

#================================================================================================================================
"""
readable()  - checks if a file can be read or not if yes it returns True
readline()  - reads a single line from the file as a string
readlines() - reads all the lines at once and return them as alist of strings

"""

with open("sample_1.py","r+")as file:

    print(file.read())

#==================================================================================================================================
