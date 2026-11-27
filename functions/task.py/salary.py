"""
Create salary(basic).
Sample Input: salary(20000)
Expected Output: 26000

"""

def salary(basic):

    HRA = basic * 0.15

    DA = basic * 0.10

    PF = basic * 0.05

    gross = basic + HRA + DA + PF

    print(gross)

salary(20000)

