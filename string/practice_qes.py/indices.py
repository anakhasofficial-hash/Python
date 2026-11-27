# Print characters at even indices.
# Sample Input: Python

# even indicies = 0,2,4.....

text = "python"

for i in text:

    if text.index(i) % 2 == 0:

        print(i)