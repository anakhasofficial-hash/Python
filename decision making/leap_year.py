# leap year

# century year 2000,1900

# divisible by 100
# divisible by 400

# non century year 1985,1850

# not divisible by 100
# divisible by 4


# check whether leap year or not

year = int(input("enter a year: "))

if year % 100 != 0 and year % 4 == 0 or year % 400 == 0:

    print(f"{year} is a leap year")

else:

    print(f"{year} is not a leap year")

year = int(input("enter a year: "))

print(f"{year}is a leap year" if year % 100 != 0 and year % 4 == 0 or year % 400 == 0 else f"{year} is not a leap year ")
