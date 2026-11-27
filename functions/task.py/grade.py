"""
Create result(mark).
Sample Input: result(91)
Expected Output: A Grade

"""

def result(mark):

    if mark >= 95:

        print("A+ Grade")

    elif mark >= 90:

        print("A Grade")

    elif mark >= 85:

        print("B+ Grade")

    elif mark >= 80:

        print("B Grade")

    elif mark >= 75:

        print("C Grade")

    elif mark >= 70:

        print("D grade")

    else:

        print("fail")


result(91)

