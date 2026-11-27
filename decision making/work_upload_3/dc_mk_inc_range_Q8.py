# Q8

# ariport baggage check system

# 0 kg : no luggage
# 1-15 kg (inc) : allowed
# 16 - 25 kg (inc): extra charge
# 26 - 40 kg (inc): heavy baggage
# above 40 kg : not allowed

kg = int(input("enter kg : "))

if kg == 0:

    print("no luggage")

elif kg <= 15:

    print("allowed")

elif kg <= 25:

    print("extra charge")

elif kg <= 40:

    print("heavy baggage")

else:

    print("not allowed")

