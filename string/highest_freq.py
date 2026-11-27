# get the charecter with highest frequency

text = "programmming"

largest = 0

new = ""

for i in text:

    if text.count(i) > largest:

        largest = text.count(i)

        new = i

print(f"the element {new} has the largest frequency of {largest}")

