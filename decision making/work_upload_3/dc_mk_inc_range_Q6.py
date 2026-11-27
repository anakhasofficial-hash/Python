# mobile data usage alert

# 0 GB: no usage
# 1-2 GB (inc): normal usage
# 3-5 GB (inc): high usage
# 6-8 GB (inc): warning
# above 8 GB: limit exceeded

data = int(input("enter used data : "))

if data == 0:

    print("No usage")

elif data <= 2:

    print("Normal usage")

elif data <= 5:

    print("high usage")

elif data <= 8:

    print("Warning")

else:

    print("Limit exceeded")

