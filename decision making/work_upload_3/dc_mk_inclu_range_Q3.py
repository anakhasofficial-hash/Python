# Q3
 
# hospital emergency priority system

# 0 - no treatment required
# 1-3 : (inclu) normal checkup
# 4-6 : (inc) priority consultation
# 7-8 : (inc) emergency ward
# 9-10 :(inc) ICU admission

priority_num = int(input("enter priority number: "))

if priority_num == 0:

    print("no treatment required")

elif priority_num <= 3:

    print("Normal checkup")

elif priority_num <= 6:

    print("priority cosultation")

elif priority_num <=8:

    print("emergency ward")

elif priority_num <= 10:

    print("ICU admission")

else:
    print("invalid input")