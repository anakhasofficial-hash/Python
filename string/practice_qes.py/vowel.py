#  Count how many times each vowel appears.
# Sample Input: Education

text = "Education"

vowel = "AEIOUaeiou" 

count = 0

new = ""

for i in text:

    if i not in new and i in vowel:

        new += i

        print(i,text.count(i))

    