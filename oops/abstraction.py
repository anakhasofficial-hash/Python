"""
Abstraction
-----------

> it is the feature of hiding the complex implementation and details 
  and showing only the essential feature to the user.

"""

from abc import ABC,abstractmethod
class Online_payment(ABC): # abstract class

    @abstractmethod
    def payment():  # abstract method

        pass

class Credit_card(Online_payment):

    def payment():

        pass

class Gpay(Online_payment):

    def payment():

        pass
