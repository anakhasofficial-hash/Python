# create a class mark_analyzer
# method_1 should accept the name and marks of 5 subjects
# method_2 should return the average of marks
# method_3 should display the name and average


class Mark_Analyzer():

    def __init__(self,name,marks):      # constructor

        self.name = name

        self.marks = marks

        print(f"your name and mark added succesfully")

    def average(self):

        average = sum(self.marks) / len(self.marks)

        self.average = average

    def display(self):

        print(self.name,self.average)

obj = Mark_Analyzer(name= "anakha",marks=[23,43,12,65,33])

obj.average()

obj.display()
