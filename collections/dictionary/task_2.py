students = {
    "Rahul": {
        "Python": 85,
        "SQL": 78,
        "Django": 92
    },
    "Anu": {
        "Python": 95,
        "SQL": 88,
        "Django": 90
    },
    "Arjun": {
        "Python": 72,
        "SQL": 80,
        "Django": 75
    }
}
# Print the name of each student.

name =[]

for i in students:

    name.append(i)

print(name)

# Print each student's marks in all subjects.

mark = {}

for i in students:

    mark[i] = list(students[i].values())

print(mark)

# Calculate and print the total marks of each student.

total = {}

for i in students:

    total[i] = sum(list(students[i].values()))

print(total)

# Calculate and print the average mark of each student.

averge = {}

for i in students:

    averge[i] = sum(list(students[i].values())) // len(list(students[i]))

print(averge)

# Find and print the student with the highest total marks.

highest = {}

for i in students:

    highest[i] = sum(list(students[i].values()))

topper = max(highest,key= highest.get)

print(topper,highest[topper])

# Find and print the student with the highest Python mark.

highest_student = ""

highest_python = 0

for name, marks in students.items():
    
    if marks["Python"] > highest_python:
        
        highest_python = marks["Python"]
        
        highest_student = name

print("Student with highest Python mark:", highest_student)

print("Python marks:", highest_python)

# Find and print the subject-wise highest scorer.

# Get all subjects

subjects = students["Rahul"].keys()

for sub in subjects:

    highest_student = ""

    highest_mark = 0
    
    # Check each student for this subject

    for name, marks in students.items():

        if marks[sub] > highest_mark:

            highest_mark = marks[sub]

            highest_student = name
    
    print(f"Highest in {sub}: {highest_student} - {highest_mark} marks")


"""

subject = list(students["Rahul"].keys())

for sub in subject:

    highest_score = -1

    highest_student = "" 

    for student_name,mark in 

"""