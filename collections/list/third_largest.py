num = [10, 25, 27, 40, 35]

firstnum = secnum = thirdnum = 0

for i in num:

    if i > firstnum:

        thirdnum = secnum

        secnum = firstnum

        firstnum = i

    elif i > secnum and i != firstnum:

        thirdnum = secnum

        secnum = i

    elif i > thirdnum and i != secnum:

        thirdnum = i

print(thirdnum)

