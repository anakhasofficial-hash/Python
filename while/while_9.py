# wap to get the count of numbers which are divisible by 3 and 5 from 1 to 300

i = 1

count = 0

while i <= 300:

    if i % 3 == 0 and i % 5 == 0:

        count += 1

    i += 1

print(count)


