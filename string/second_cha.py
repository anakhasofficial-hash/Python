# get all the second charecter of the string

text = "python"

new = ""

for i in text:

    if text.index(i) % 2 != 0:

        print(i)


# if same charecter in two times


text = "pythonsy"

for i in range (len(text)):

    if i % 2 != 0:

        new += text[i]

print(new)

