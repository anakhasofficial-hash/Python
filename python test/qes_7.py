#Given a pattern text=”ABEABAIACB”**

#    Write a program to print most recursive consonant from above text** 

#    Output= B


text = "ABEABAICACB"

vowels = "aeiouAEIOU"

largest = 0

char = ""

for i in text:

    if i not in vowels:

        count = text.count(i)

        if count > largest:

            largest = count

            char = i

print(char,largest)