# Find the first occurrence of a given character.
# Sample Input: String=programming, Character=r

text = "programming"

ch = "r"

for i in text:

    index = text.index(ch)

    print(f"the first occurence of {ch} is {index}")

    break

