"""
string = "AABBCDAB"

find the first recursive(repeating) charecter o/p = "A"

Find all charecter in the string that occur more than once and display their counts

Find first charecter in the string that does not repeat
"""

string = "AABBCDAB"

count = 0

for i in string:

    if string.count(i) > 1:

        print (i)

        break

new = ""

for i in string:

    if string.count(i) > 1 and i not in new:

        print(f"{i} = {string.count(i)}")

        new += i


for i in string:

    if string.count(i) == 1:

        print(i)