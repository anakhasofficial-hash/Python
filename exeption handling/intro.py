"""
Exeption handling
-----------------

> Exception is the error occuring during the runtime (progamm is running)
> While getting an exception python stop the excecution abruptly and getting a traceback

By exception handling
---------------------

program start >> exception occures >> exception can be handled >> program continues

handles the exception using try,except,finally

try -  try block used to keep the risky code(where the exception may occur during runtime)

except  -  except block runs only if any exception occurs in try block

finally -  this block of runs always whether execution occurs or not
========================================================================================================
"""
# try/exept

# num_1 = int(input("enter a number: "))

# num_2 = int(input("enter an another number : "))

# try:

#     result = num_1 / num_2

#     print(result)

#     # try block used to keep the risky code(where the exception may occur during runtime)

# except:

#     print("zero division is not possible")

#     # except block runs only if any exception occurs in try block

# print("end")

#======================================================================================================

# try:

#     num = int(input("enter a number :"))

#     print(100/num)

# except ZeroDivisionError:

#     print("zero division is not possible")

# except ValueError:
     
#     print("enter a proper number")

# print("thank you")

#============================================================================================================

# wap to get the index number from the user and display the element from the given list

# words = ["python","java","c","abc","def","machine"]

# try: 
#     index = int(input("enter a number: "))

#     print(words[index])

# except ValueError:

#     print("enter a proper integer")

# except IndexError:

#     print("enter a valid position")

# finally:

# # this block of runs always whether execution occurs or not

#     print("thank u")

#==================================================================================================

# get a key from the user and display the value

# element = {"name":"arun","place":"kochi","age":22 }

# key = input("enter a key: ")

# try:

#     print(element[key])

# except KeyError:

#     print("enter a proper key")

# finally:

#     print("Thank you")

#====================================================================================================
# "tecnical ***imp"

"""
raise
-----

> used to create a exception mannually if it doesn't meet any condition
> using raise we can throw custom exception during the runtime
> we can raise ValueError,IndexError.................
> used when we want to stop the excecution because a condition is Invalid 

"""
#========================================================================================================
# raise

age = int(input(" enter a number: "))

if age < 18:

    raise Exception("Invalid age")

print("Thank u")

print("hello")

#=========================================================================================================
"""
assert >> AssertError
---------------------

> Used to check a condition is True. If the condition is False python automatically raises a AssertError

> Used for debbugging and unit testing to catch program mistakes 

syntax
-----

assert condition, 'Error message

"""
#============================================================================================================
# assert

age = int(input("enter the age: "))

assert age > 18,'Invalid age'

print("Thank you")

#=============================================================================================================

