# . Count occurrences of a given character without count().

word = "occurence"

ch = "c"

count = 0

for i in word:

    if i == ch:

        count += 1

print(count)