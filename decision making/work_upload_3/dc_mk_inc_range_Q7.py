# water reservoir monitoring system

# 0 % : reservoir empty
# 1% - 25% (inc) :critical level
# 26% - 50% (inc) : low level
# 51% - 75% (inc) : normal level
# 76% -100% (inc) : full capacity
# above 100% : flood alert

water_level = int(input("enter water percentage: "))

if water_level == 0:

    print("reservoir epmty")

elif water_level <= 25:

    print("critical lavel")

elif water_level <= 50:

    print("low level")

elif water_level <= 75:

    print("normal level")

elif water_level <= 100:

    print("full capacity")

else:

    print("flood alert")
