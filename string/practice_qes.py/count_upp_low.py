# . Count the number of uppercase and lowercase letters in a string.
#   Sample Input: PyTHon123

text = "PyTHon123"

uppercase = 0

lowercase = 0

for i in text:

    if i.isupper():

        uppercase += 1

    elif i.islower():

        lowercase += 1

print(f"uppercase = {uppercase}lowercase = {lowercase}")
