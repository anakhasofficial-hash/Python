# Create a Python class named 
# StudentResultAnalyzer to analyze the marks of a student.
# 1. getmarks()
# Read the marks of 5 subjects as a list from the user.
# Store the list for use in other methods.
# 2. displaymarks()
# Display all the marks entered by the student.
# 3. totalmarks()
# Calculate and display the total marks.
# 4. averagemarks()
# Calculate and display the average marks.
# 5. highestmark()
# Display the highest mark
# 7. countpassed_subjects()
# A subject is considered passed if the mark is 35 or above

class StudentResultAnalyzer():

    def getmark(self):

        self.marks = []

        for i in range (5):

            mark = int(input("enter marks:"))

            self.marks.append(mark)

        return self.marks
    
    def displaymarks(self):

        print(self.marks)

    def totalmarks(self):

        print(sum(self.marks))

    def averagemarks(self):

        print(sum(self.marks)//5)

    def highestmark(self):

        print(max(self.marks))

    def countpassed_subjects(self):
        
        count = 0

        for i in self.marks:

            if i > 35 :

                count += 1

        print(count)

obj = StudentResultAnalyzer()

obj.getmark()

obj.displaymarks()

obj.totalmarks()

obj.averagemarks()

obj.highestmark()

obj.countpassed_subjects()