"""
Write a Python program to determine whether a student is eligible for a scholarship.

The program should accept:

Student Mark
Family Income
Rules
If the mark is 80 or above:
Check the family income.
If the income is less than or equal to ₹2,00,000, the student is eligible for a Full Scholarship.
Otherwise, the student is eligible for a Partial Scholarship.
If the mark is between 60 and 79:
If the income is less than or equal to ₹1,00,000, the student is eligible for a Partial Scholarship.
Otherwise, No Scholarship.
If the mark is below 60:
No Scholarship.

"""

student_mark = int(input("enter mark of the student: "))

family_income = int(input("enter family income: "))

if student_mark >= 80:

    if family_income <= 200000:

        print("eligible for full scholarship")

    else:

        print("eligible for prtial scholarship")

elif student_mark >= 60 and student_mark <= 79:

    if family_income <= 100000:

        print("eligible for partial scholarship")

    else:

        print("no scholarship")

else:

    print("no scholarship")

