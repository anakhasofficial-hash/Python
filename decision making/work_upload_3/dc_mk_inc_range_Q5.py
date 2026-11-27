# parking fee system

# 0 hrs : invalid entry
# 1-2(inc): 20
# 3-5(inc): 50
# 6-10(inc):100
# above 10 hrs:200

hours = int(input("enter parking hours: "))

if hours == 0:

    print("invalid entry")

elif hours <= 2:

    print("parking fee is 20")

elif hours <= 5:
    
    print("parking fee is 50")

elif hours <= 10:

    print("parking fee is 100")

else:

    print("parking fee is 200")


