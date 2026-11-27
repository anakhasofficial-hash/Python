# Q1

# smart traffic fine system

# 0-60 (inclu): safe driving
# 61-80(inclu): warning
# 81-100(inclu):fine 500
# 101-120(incl):fine 2000
# above 120:licence suspension reccomended

speed = int(input("enter speed of vehicle : "))

if speed <= 60 :
    
    print("safe driving")

elif speed <= 80:

    print("warning")

elif speed <= 100:

    print("fine 500")

elif speed <= 120:

    print("fine 2000")

else:

    print("Licence suspension reccomended")
