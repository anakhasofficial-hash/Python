#  Remove all spaces from a string.
# Sample Input: Python is easy

text = "python is easy"

new = "" 

for i in text:

    if i != " ":
        
        new += i

print(new)

# or

text = "python is easy"

text = text.replace(" ","")

print(text)

