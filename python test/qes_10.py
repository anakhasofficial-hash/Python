#  wap to print sum of even and odd indexed digits in a given number

num = 12345678

sum_even = 0

sum_odd = 0

for i in range(len(str(num))):

    digit = int(str(num)[i])

    if digit % 2 == 0:

        sum_even += i

    else:

        sum_odd += i

print("even sum = ",sum_even)

print("odd sum = ",sum_odd)