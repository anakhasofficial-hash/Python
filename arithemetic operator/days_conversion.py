# wap to user to enter the number of days
# convert the days into total hours(24* number of days)
# convert the total hours into minutes (houres*60)
# convert the total minutes into seconds (minutes*60)

number_days = int(input("enter the number of days:"))

print(number_days)

total_hours = number_days * 24

print(total_hours)

total_minutes = total_hours * 60

print(total_minutes)

total_seconds = total_minutes * 60

print(total_seconds)

print("the total number of hours",total_hours,"the total number of minutes",total_minutes,"the total seconds",total_seconds)

# fstring

print(f"the total number of houres{total_hours},the total number of minutes{total_minutes},the total saconds{total_seconds}")

