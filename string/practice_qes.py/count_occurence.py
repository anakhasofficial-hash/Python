# Count the occurrence of a given character.
# Sample Input: String=programming, Character=g

text = "programming"

ch = "g"

count = 0

for i in text:

    if i == ch:

        count += 1

print(count)