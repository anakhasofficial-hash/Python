# create a class calculator and define methods

# add two numbers and return the sum

# to get the reminder of two numbers

class Calculator():

    def add_nums(self,num_1,num_2):

        return num_1 + num_2
    
    def reminder_nums(self,num_1,num_2):

        return num_1 % num_2
    

obj_1 = Calculator()

print(obj_1.add_nums(2,6))

print(obj_1.reminder_nums(8,2))