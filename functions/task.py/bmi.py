"""
Create bmi(weight,height).
Sample Input: bmi(70,1.75)
Expected Output: 22.86


bmi = weight_kg/ (height_m ** 2)

"""

def bmi(weight,height):

    #height_m = height / 100

    bmi = weight / (height ** 2)

    print(bmi)

bmi(70,1.75)
