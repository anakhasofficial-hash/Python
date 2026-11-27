"""
Given a dictionary of student names and marks, print the student with the highest
mark.
students={Rahul:82, Anu:91, Arjun:78, Meera:95} Output:Meera

"""

students={"Rahul":82, "Anu":91, "Arjun":78, "Meera":95}

heightst_name = ""

heighest_mark = 0

for name, mark in students.items():

    if mark > heighest_mark:

        heighest_mark = mark

        heightst_name = name

print(heightst_name,heighest_mark)