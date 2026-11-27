"""
an armstrong number is a number that equals the sum of its own digits,
where each digit is raised to the power of the total number of digits

"""
# IMP**

# 153 >>> 1 ** 3 + 5 ** 3 + 3 ** 3     # 1 + 125 + 27

# len() returns the total number of cherecters in the string


number = int(input("enter a number:"))

sum = 0

temp = number

length = len(str(number))

while number > 0:

    digit = number % 10

    sum += digit ** length

    number //= 10

print("armstrong" if sum == temp else "not armstrong")