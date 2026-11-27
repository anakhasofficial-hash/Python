# spy number is a positive integer where the sum of its digits equal to the product of its digits


number = 1124

sum = 0

product = 1

for i in str(number):

    sum += int(i)

    product *= int(i)

print(f"spy" if sum == product else "not spy")

# while loop

number = 1124

sum = 0

product = 1

while number > 0:

    digit = number % 10

    sum += digit

    product *= digit

    number= number // 10

print(f"spy" if sum == product else "not spy")


    