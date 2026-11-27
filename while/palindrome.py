# indrome  means reversing a number and check if the number is same

number = int(input(" enter a number: "))

temp = number

reversed = 0

while number > 0:

    digit = number % 10

    reversed = reversed * 10 + digit

    number //= 10

print("indrome" if reversed == temp else "not indrome")

