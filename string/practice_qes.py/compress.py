# Compress a string (Example: aaabbc -> a3b2c1).
# Sample Input: aaabbcccc

text = "aaabbcccc"

new = ""

for i in text:

    if i not in new:

        new += i + str(text.count(i))

print(new)

