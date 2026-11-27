# add the students name and mark arun = 67

n = 3

file = open("details.txt","w")

for i in range(n):

    student_name = input("enter name : ")

    mark = int(input("enter the mark: "))

    file.write(f"{student_name} - {mark}\n")

file.close()
#============================================================================

# get largest and smallest mark in a list

file = open("details.txt","r")

