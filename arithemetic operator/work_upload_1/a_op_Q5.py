# Q5

# convert days into years,months and remaining days

days = int(input("enter number of days : "))

year = days // 365

remaining_days = days % 365

month = remaining_days // 30

day = remaining_days % 30

print(f"year = {year}")

print(f"month = {month}")

print(f"remaining days = {day}")



