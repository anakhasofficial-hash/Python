"""
Find Palindrome and Armstrong Numbers
Sample Input: [121,153,123,370,454,407,99]
Bonus. Most Frequent Character
Given ['apple','banana','grapes'], find the most frequent character

"""

numbers = [121,153,123,370,454,407,99]

for i in numbers:

    if str(i) == str(i)[::-1]:

        print(i,"is palindrome")

    lenght = len(str(i))

    total = 0

    for j in str(i):

        total += int(j) ** lenght

    if total == i :

        print(i,"is armstrong")

# charecters

elements = ['apple','banana','grapes']

frequent_char = []

for word in elements:

    count = 0

    for i in word:

        if word.count(i) > count:

            count = word.count(i)

            char = i

    if count > 1:

     frequent_char.append(char)

print(frequent_char)
