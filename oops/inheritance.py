"""
Inheritance   (imp)(technical)
-----------

> it is the technique in which the one class(Child) acquires the property and 
 behaviour(methods) of another class(parent/base class), enables cde reusability.

"""

class Parent():

    def method1(self):

        print("hello")

    def method2(self):

        print("mrng")

class Child(Parent):    # inheriting the base class (Parent)
                        # here Child is the derived class

    pass

obj1 = Child()

obj1.method1()      # we can call the methods from parent class due to inheritence

obj1.method2()


"""
Type of inheritence
-------------------

> single level inheritence  - one child class inherits from one parent class.

> multiple inheritence      - one child class inheritsa from more than one parent class.

> multi level inheritence   - a class inherits from a class that already inherited from another class.

> hybrid inheritence        - a combination of two or more types of inheritence.


"""

class A():

    def method1(self):

        print("hello")

class B(A):    # single level inheritence

    def method2(self):

        print("gudmrng")

class C():

    def method3(self):

        print("hello world")

class D(A,B):    # multiple inheritence

    def method4(self):

        print("good")

class E(B):      # multi level inheritence

    def method3(self):

        print("hello world")