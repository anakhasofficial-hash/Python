# BMI (Body mass Index)

# wap to find bmi

# BMI= weight/height_m** 2

weight_kg = float(input("enter the weight in kg:" ))

height = float(input("enter the height in cm: "))

height_m = height/100

bmi = weight_kg/ (height_m ** 2)

print(bmi)
