"""
Replace Every Vowel with '*'
Sample Input: ['python','education','apple']

"""

elements = ['python','education','apple']

vowels = "AEIOUaeiou"

lis = []

for i in elements:

    new_word = ""

    for j in i:

        if j in vowels:

            new_word += "*"

        else:

            new_word += j

    lis.append(new_word)

print(lis)