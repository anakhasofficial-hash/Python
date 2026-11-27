# create a class atm
# method_1 should accept the name and balance 
# method_2 used to deposit the amount 
# method_3 used to withdraaw the amount 
# method_4 used to display the name and current balance

class Atm():

    bank_name = "sbi"       # atributes
    location = "kochi"

    def get_details(self,name,balance):

        self.name = name

        self.balance = balance

        print(f"the user {name} has added succesfully in {self.bank_name} ")

    def deposit(self,amount):

        self.balance += amount

        print(f"the {amount} has been deposited succesfully")

    def withdraw(self,amount):

        if amount > self.balance:

            print("insufficeint balance")

        else:

            self.balance -= amount

            print("withdrawal succesfull")

    def display(self):

        print(self.name,self.balance)

obj = Atm()

obj.get_details(name= "ammu",balance= 50000)

obj.deposit(30000)

obj.withdraw(4000)

obj.display()

print(obj.bank_name,obj.location)