"""
Polymorphism
------------

> The ability of different classes to respond to the same 
  method call in their own unique way

> same method but different implementation(functionally)

"""

class A():

    def method_1(self,a,b):

        print(a + b)

class B():

    def method_2(self,a,b,c):

        print(a*b*c)
#=========================================================================================================================
"""
Method overloading
------------------

> A programming feature where a class has multiple methods
  with the sme name but different parameters

> It do not support in python

"""

class A():

    def method_1(self,a,b):

        print(a+b)

    def method_1(self,a,b,c):

        print(a*b*c)

#=========================================================================================================================
"""
Method overriding
-----------------

> It is a feature that lets a child class provide its own specific 
  version of a method already defined in its parent class

> If there is inheritence then we call method overriding

"""

class A():

    def method_1(self):

        print("hello")

class B(A):

    def method_1(self):
        print("helloworld")

obj = B()

obj.method_1()

#===============================================================================================================================