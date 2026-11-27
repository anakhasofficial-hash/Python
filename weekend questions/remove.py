# remove duplicate charecter while maintaining order
# input: programming  output : progamin

charecter = "programming"

new = ""

for i in charecter:

    if i not in new:

        new += i

print(new)