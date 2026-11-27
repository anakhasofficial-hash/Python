# harshad is a positive integer that is divisible by the sum of digits


number = 18

temp = number

sum = 0

while (number > 0):

    digit = number % 10

    sum += digit

    number //= 10

print(f"harshad" if temp % sum == 0 else "not harshad")


# for loop

number = 18

sum = 0

for i in str(number):  # for i in "18" i = "8" str()
# convert into string because it is iterable and i can get each charecter from the string in each loop(first loop = "1",secnd loop = "8")

    sum += int(i)

# convert into string to int because addition is not possible in string

print(f"harshad" if temp % sum == 0 else "not harshad")
